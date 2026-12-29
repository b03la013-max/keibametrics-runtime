"""KeibaMetrics BAN race-day autopilot (帯広). v4.0-BAN, Owner decisions 2026-11-18/19.

tick: discover the day's 帯広 races (楽天 baba 03) -> per race at post-35..post-6 min fetch the card,
build horses (card + NAR ledger + feeds), evaluate + compile (三連複/三連単, cap 30), render the tree,
freeze, deliver once to the dedicated BAN issue before post-5 -> after post+12 min read the official
result and settle (PFS, First Failure Layer). Every 楽天 request keeps the LOCAL >=61 s spacing.

Env: KM_BAN_OUT (default runtime/banei_autopilot/output), KM_BAN_NAR_DIR (Owner's NAR extract),
KM_BAN_FEED_DIR (collector outputs), KM_BAN_DELIVERY_ISSUE, GH_TOKEN.
"""
import argparse
import hashlib
import json
import math
import os
import sys
import time
from datetime import datetime, timedelta, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.append(str(HERE.parent / 'local_autopilot'))
sys.path.append(str(HERE.parent.parent))
import engine  # noqa: E402
import tickets  # noqa: E402
import render  # noqa: E402
import source  # noqa: E402
import kintaro  # noqa: E402
import rakuten as RK  # noqa: E402
import settle as ST  # noqa: E402

JST = timezone(timedelta(hours=9))
REPO = 'b03la013-max/keibametrics-runtime'
PRED_FROM, CUTOFF, RESULT_AFTER = 35, 5, 12          # minutes relative to post time
CHECK10 = 10                                          # 直前見直し (地方版 checkpoint10 と同じ: 発走10分前)


def now_jst():
    return datetime.now(JST)


def log(out, *a):
    line = now_jst().strftime('%H:%M:%S ') + ' '.join(str(x) for x in a)
    print(line, flush=True)
    with (out / 'autopilot_log.txt').open('a') as f:
        f.write(line + '\n')


def dump(p, obj):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(obj, ensure_ascii=False, indent=1, default=str) + '\n')


def _gh(method, path, body=None):
    import urllib.request
    tok = os.environ.get('GH_TOKEN') or os.environ.get('GITHUB_TOKEN')
    req = urllib.request.Request('https://api.github.com' + path, method=method,
                                 data=None if body is None else json.dumps(body).encode(),
                                 headers={'Authorization': f'Bearer {tok}', 'Accept': 'application/vnd.github+json',
                                          'Content-Type': 'application/json', 'User-Agent': 'km-ban-autopilot'})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.loads(r.read().decode())


ISSUE_CAP = 2450   # GitHub は 2,500 コメントの Issue への投稿を 403 で拒む（地方の #424 が 2026-12-14 15:23 JST に到達）
_ISSUE_NEXT = {}   # 設定の Issue -> 使用中の続きの Issue
_ISSUE_CHECKED = set()


def _continuation_issue(base):
    """司令部20 2026-12-14（Drive q-1201）P0-01 のばんえい版：同じ題名＋（続きN）の空きのある Issue、無ければ作る。"""
    root = _gh('GET', f'/repos/{REPO}/issues/{base}')
    title = (root.get('title') or f'delivery #{base}').split('（続き')[0]
    listed = _gh('GET', f'/repos/{REPO}/issues?state=all&per_page=100&sort=created&direction=desc')
    conts = [i for i in listed if not i.get('pull_request') and (i.get('title') or '').startswith(title + '（続き')
             and int(i['number']) > int(base)]
    room = [i for i in conts if i.get('state') == 'open' and not i.get('locked') and int(i.get('comments') or 0) < ISSUE_CAP]
    if room:
        return str(max(int(i['number']) for i in room))
    new = _gh('POST', f'/repos/{REPO}/issues',
              {'title': f'{title}（続き{len(conts) + 1}）',
               'body': f'#{base} がコメント上限（2,500件）に近づいた／達したため、ばんえいの配信をこちらに続けます。'})
    return str(new['number'])


def _full(cur):
    return int(cur.get('comments') or 0) >= ISSUE_CAP or cur.get('state') != 'open' or cur.get('locked')


def post_issue_comment(issue, body):
    """配信・警告の投稿。実行ごとに1回、Issue の残りを確かめ、上限の手前で続きの Issue へ移る。
    上限で 403 になった場合も続きへ移って1回だけ送り直す（他の 403 はそのまま上げる）。券面・数値は変えない。"""
    import urllib.error
    key = str(issue)
    if key not in _ISSUE_NEXT and key not in _ISSUE_CHECKED:
        _ISSUE_CHECKED.add(key)
        try:
            if _full(_gh('GET', f'/repos/{REPO}/issues/{key}')):
                _ISSUE_NEXT[key] = _continuation_issue(key)
        except Exception:
            pass
    target = _ISSUE_NEXT.get(key, key)
    try:
        return _gh('POST', f'/repos/{REPO}/issues/{target}/comments', body)
    except urllib.error.HTTPError as exc:
        if exc.code != 403 or not _full(_gh('GET', f'/repos/{REPO}/issues/{target}')):
            raise
        _ISSUE_NEXT[key] = _continuation_issue(key)
        return _gh('POST', f'/repos/{REPO}/issues/{_ISSUE_NEXT[key]}/comments', body)


def discover(reader, day, out):
    top = reader.client.get('/')
    prefix = source.day_meeting(top, day)
    if not prefix:
        # 楽天のトップに今日の帯広が無い。開催が無いと確定したのではなく「確認した時点で無い」なので、確認の時刻を残し
        # tick が一定時間ごとに確認し直す（司令部 12/18：最初の確認で空になると、その日は二度と見直さなかった）
        q = {'day': day, 'races': {}, 'meeting': None, 'discovered_at': now_jst().isoformat()}
        dump(out / 'queue.json', q)
        return q
    menu = source.parse_menu_ban(reader.card_page(f"{day.replace('-', '')}{source.BABA}03000001"), day)
    races = {}
    for no, rid, hhmm in menu:
        h, m = map(int, hhmm.split(':'))
        post = datetime.strptime(day, '%Y-%m-%d').replace(hour=h, minute=m, tzinfo=JST)
        races[f'{no:02d}'] = {'no': no, 'rid': rid, 'post': post.isoformat(), 'state': 'DISCOVERED'}
    q = {'day': day, 'meeting': prefix, 'races': races, 'discovered_at': now_jst().isoformat()}
    dump(out / 'queue.json', q)
    log(out, 'DISCOVERED', prefix, len(races), 'races')
    return q


CALLOFF_PROBE_NEAR_MIN = 15     # 次の発走前レースが90分以内: 一覧を15分ごと（地方版と同じ。楽天1回＝61秒の間隔）
CALLOFF_PROBE_FAR_MIN = 60
CALLOFF_PROBE_HORIZON_MIN = 90
CALLOFF_SKIP_STATES = ('ABANDONED', 'SETTLED', 'MISSED_DEADLINE')


def _prestart(q, now):
    """発走前で、まだ送信・再計算・精算の対象になりうるレース [(発走までの分, key, r)]。"""
    out = []
    for key, r in q['races'].items():
        if r.get('state') in CALLOFF_SKIP_STATES:
            continue
        mins = (datetime.fromisoformat(r['post']) - now).total_seconds() / 60
        if mins > 0:
            out.append((mins, key, r))
    return sorted(out)


def mark_calloffs(q, out, html, now, source_tag='RAKUTEN_PAGE_NOTICE'):
    """ページが中止と告げている発走前のレースを ABANDONED にする（source.parse_calloff_ban）。印を付けた key を返す。"""
    hits = source.parse_calloff_ban(html, q['day'], q.get('meeting'))
    marked = []
    for mins, key, r in _prestart(q, now):
        ev = hits.get(r['no'])
        if not ev:
            continue
        r['abandoned'] = {'detected_at': now.isoformat(), 'evidence': ev, 'refund': 'ALL', 'source': source_tag,
                          'minutes_before_post': round(mins, 1), 'state_before': r.get('state'),
                          'delivered_before': bool(r.get('delivered'))}
        r['state'] = 'ABANDONED'
        log(out, 'RACE_CALLED_OFF_PRESTART', key, ev, round(mins, 1))
        marked.append(key)
    return marked


def calloff_probe(reader, q, out, now):
    """Owner 2026-12-07 決定3「中止レースへの送信を止める」（地方版 e6959ba9e3 と同じ考え方）: 送信・再計算・再試行の前に、
    主催者の中止告知（楽天の帯広の場別レース一覧に転載されたもの。keiba.go.jp は robots で不可）を読み、中止が決まった
    発走前のレースを ABANDONED にする。ABANDONED のレースには予想・配信・直前見直し（Rev2）・オッズ取得・精算の再試行をしない。
    1 tick に一覧1ページまで（次の発走前レースが90分以内なら15分ごと、それ以外は60分ごと）。失敗しても止めない。
    q が変わったら True。"""
    rows = _prestart(q, now)
    if not rows:
        return False
    probes = q.setdefault('calloff_probe', {})
    every = CALLOFF_PROBE_NEAR_MIN if rows[0][0] <= CALLOFF_PROBE_HORIZON_MIN else CALLOFF_PROBE_FAR_MIN
    last = probes.get('last')
    if last and (now - datetime.fromisoformat(last)).total_seconds() < every * 60:
        return False
    probes['last'] = now.isoformat()
    rid = source.calloff_list_rid(q['day'], q.get('meeting'))
    try:
        html = reader.card_page(rid)
    except RK.SourceStop:
        raise
    except Exception as exc:
        probes['last_error'] = f'{type(exc).__name__}:{str(exc)[:120]}'
        log(out, 'CALLOFF_PROBE_FAIL', rid, probes['last_error'])
        return True
    probes.pop('last_error', None)
    mark_calloffs(q, out, html, now, source_tag='RAKUTEN_RACE_LIST_PRESTART')
    return True


class CalloffReader:
    """Reader の包み: 予想・直前見直しで取る出馬表も、追加の取得なしで日付つきの中止告知を読む。"""
    def __init__(self, reader, q, out):
        self._reader, self._q, self._out = reader, q, out

    def __getattr__(self, name):
        return getattr(self._reader, name)

    def card_page(self, rid):
        html = self._reader.card_page(rid)
        try:
            mark_calloffs(self._q, self._out, html, now_jst())
        except Exception as exc:
            log(self._out, 'CALLOFF_NOTICE_FAIL', rid, f'{type(exc).__name__}:{str(exc)[:120]}')
        return html


_SKILLED = {}


def predict(reader, q, key, out, hist, rev=1):
    r = q['races'][key]
    html = reader.card_page(r['rid'])
    if r.get('state') == 'ABANDONED':                     # 出馬表の告知で中止を知った（Owner 2026-12-07 決定3）
        log(out, 'SKIP_CALLED_OFF', key, 'predict' if rev == 1 else f'rev{rev}')
        return None
    card = source.parse_card_ban(html)
    hdr = RK.parse_header(html)
    moisture = source.moisture_from_header(html)
    feeds = {k: source.load_feed(os.environ.get('KM_BAN_FEED_DIR'), q['day'], k) for k in ('kintaro', 'sbo', 'keibabook', 'official')}
    sbo_meta = None
    try:                                                  # 水分ボンバー: 3 indices + 当日馬場水分 for every race
        import sbo as SBOMOD
        sb = source.sbo_race(SBOMOD.Client(out.parent / 'sbo_state.json'), q['day'], r['no'])
        feeds['sbo'] = {str(r['no']): {'table': sb['table']}}
        sbo_meta = {'sha256': sb['sha256'], 'horses': len(sb['table']), 'moisture': sb['moisture']}
        if moisture is None:
            moisture = sb['moisture']
    except Exception as e:                                # SBO hold / layout change -> own index only
        log(out, 'SBO_FAIL', key, f'{type(e).__name__}:{str(e)[:80]}')
    if not feeds['kintaro'].get(str(r['no'])):
        cache = Path(os.environ.get('KM_BAN_CACHE', out.parent / '.cache'))
        links = source.load_feed(os.environ.get('KM_BAN_FEED_DIR'), q['day'], 'kintaro_links')
        pdf = kintaro.fetch(q['day'], r['no'], cache / q['day'] / f"kintaro_{r['no']:02d}.pdf", url=links.get(f"{r['no']:02d}"))
        if pdf:
            try:
                feeds['kintaro'] = {**feeds['kintaro'], str(r['no']): kintaro.parse(pdf)}
            except Exception as e:                       # layout change -> REFERENCE, never a crash
                log(out, 'KINTARO_PARSE_FAIL', key, type(e).__name__)
    name = hdr.get('race_name') or ''
    import derive
    hist.get('')                                           # LazyHist: load the NAR ledger before the jockey table
    if id(hist) not in _SKILLED:
        _SKILLED[id(hist)] = derive.jockey_stats(hist)[1]
    import challengers
    import registry
    reg = registry.load(out.parent)                              # 本番の設定（自動昇格で更新される）と影の候補
    prod_cfg = reg['production'].get('config') or {}

    def rebuild():
        return source.build_horses(card, moisture, q['day'], hist, feeds, r['no'], race_name=name,
                                   skilled=derive.jockey_stats(hist)[1])
    with challengers.applied(prod_cfg):
        horses = (source.build_horses(card, moisture, q['day'], hist, feeds, r['no'], race_name=name,
                                      skilled=_SKILLED[id(hist)]) if not prod_cfg.get('cuts') else rebuild())
        race = {'moisture': moisture, 'special': any(k in name for k in ('特別', '賞', '杯', '記念')) and 'Ｃ' not in name,
                'young': '2歳' in name or '２歳' in name, 'horses': horses, 'pace': derive.race_pace(horses)}
        ev = engine.evaluate(race)
        tk = tickets.compile_race(ev)
    ev['ruleset_version'] = reg['production']['version']
    shadow = challengers.run_all(race, rebuild, reg['candidates'], prod_cfg)
    feeds_present = [k for k, v in feeds.items() if v]
    feeds_present_race = race_feeds_present(feeds, r['no'])   # 司令部3 12/11 §3(D)：当該Rに供給があった feed（記録のみ）
    if not feeds['kintaro'].get(str(r['no'])):                 # barrier evidence missing -> not FORMAL (spec 5-3)
        tk['formality'] = 'REFERENCE-RENDERED'
    feed_missing = [k for k in REQUIRED_FEEDS if k not in feeds_present_race]
    if not any((x.get('nar_starts') or 0) > 0 for x in ev['rows']):      # 過去成績が全頭ゼロ＝NAR の台帳が読めていない
        feed_missing.append('nar_history')
    feed_files = feed_file_audit(os.environ.get('KM_BAN_FEED_DIR'), q['day'], os.environ.get('KM_BAN_NAR_DIR')) if feed_missing else None
    label = f"帯広{r['no']}R {r['post'][11:16]}発走"
    text, total = render.render(label, ev, tk, paper=False)
    frozen = now_jst().isoformat()
    sha = ticket_sha(tk)
    rec = {'race': r, 'header': hdr, 'moisture': moisture, 'pace': race['pace'], 'derive_cuts': derive.CUTS, 'sbo': sbo_meta, 'feeds_present': feeds_present, 'feeds_present_race': feeds_present_race, 'frozen_at': frozen,
           'ticket_sha256': sha, 'evaluation': ev, 'tickets': tk, 'text': text}
    # full ledger (SBO / キンタロー derived numbers) stays private on the Mac; the public file keeps composites only
    cache = Path(os.environ.get('KM_BAN_CACHE', out.parent / '.cache'))
    sfx = '' if rev == 1 else f'.rev{rev}'
    rec['revision'] = rev
    if feed_missing:                                      # 12/29 反省会 P0：情報源の欠落をその場で記録・警告（本番の判定は不変）
        rec['feed_missing'] = feed_missing
        rec['feed_files'] = feed_files
        log(out, 'FEED_MISSING', key, f'rev{rev}', ','.join(feed_missing), 'files', json.dumps(feed_files, ensure_ascii=False))
        if os.environ.get('KM_BAN_FEED_DIR'):              # 収集先の設定が無い環境（試験・手元）は記録だけ
            alert(q, out, 'FEED_MISSING', '+'.join(feed_missing), feed_missing_message(r, rev, feed_missing, feed_files))
    dump(cache / q['day'] / f'R{key}{sfx}.full.json', rec)
    PRIVATE = ('idx', 'idx_src', 'bsi', 'isv', 'barrier_mean_sec')
    pub = dict(rec, evaluation=dict(ev, rows=[{k: v for k, v in x.items() if k not in PRIVATE} for x in ev['rows']]))
    dump(out / f'R{key}{sfx}.json', pub)
    (out / f'R{key}{sfx}.md').write_text(text + '\n')
    dump(out / f'R{key}{sfx}.shadow.json', {'frozen_at': frozen, 'prereg': challengers.PREREG['registered_at'],
                                            'candidates': shadow, **production_receipt(reg), **freeze_receipt(q['day'], key, rev, card, moisture, feeds, r['no'],
                                                                           horses=horses, race_name=name)})
    try:                                                  # KAG-BAN: 発走前の Red 機械反証（本番は変えない）
        import governance
        dump(out / f'R{key}{sfx}.gov.json', governance.pre_race(pub))
    except Exception as e:
        log(out, 'GOV_FAIL', key, f'{type(e).__name__}:{str(e)[:80]}')
    if rev != 1:
        return pub
    r.update(state='PREDICTION_COMPLETE', frozen_at=frozen, ticket_sha256=sha, points=total,
             formality=tk['formality'], moisture=moisture)
    log(out, 'PREDICTED', key, total, 'pts', tk['formality'], 'feeds', feeds_present)


REQUIRED_FEEDS = ('kintaro', 'keibabook', 'sbo')   # 反省会の FEED_MISSING と同じ3種（official は特別戦だけの情報源なので含めない）


def feed_file_audit(feed_dir, day, nar_dir=None):
    """収集側の出力ファイル（<feed_dir>/<day>/<kind>.json）の有無とバイト数、NAR 台帳のフォルダの有無、実行したランナー名だけを返す
    （中身は読まない・書かない）。12/29 は Mac のランナーが止まり、18時台の再開が GitHub のランナー（ubuntu-latest）で動いたため、
    Mac にだけある収集ファイルと NAR の過去成績が無いまま 9〜12R を予想したが、その場では原因が追えなかった。"""
    base = Path(feed_dir or '') / day
    out = {'dir_exists': bool(feed_dir) and base.is_dir()}
    for kind in ('kintaro', 'kintaro_links', 'keibabook', 'official', 'sbo'):
        p = base / f'{kind}.json'
        out[kind] = p.stat().st_size if (feed_dir and p.exists()) else None
    out['nar_dir_exists'] = bool(nar_dir) and Path(nar_dir).is_dir()
    out['runner'] = os.environ.get('RUNNER_NAME')
    return out


def feed_missing_message(r, rev, missing, files):
    names = {'kintaro': 'キンタロー', 'keibabook': '競馬ブック', 'sbo': '水分ボンバー', 'nar_history': 'NAR の過去成績'}
    got = '・'.join(names.get(k, k) for k in missing)
    files = files or {}
    state = ('収集の日付フォルダがありません' if not files.get('dir_exists')
             else '収集ファイル: ' + '・'.join(f"{k}={'なし' if files.get(k) is None else str(files.get(k)) + 'B'}"
                                         for k in ('kintaro', 'kintaro_links', 'keibabook', 'official', 'sbo') if k in files))
    if 'nar_dir_exists' in files:
        state += '／NAR 台帳のフォルダ ' + ('あり' if files['nar_dir_exists'] else 'なし')
    if files.get('runner'):
        state += f"／ランナー {files['runner']}"
    hint = ('収集ファイルも NAR 台帳も無いので、Mac 以外のランナーで動いている可能性があります（Mac のランナーの状態を確かめてください）。'
            if not files.get('dir_exists') and files.get('nar_dir_exists') is False else
            '収集側（ブラウザの定期タスク）の出力を確かめてください。')
    return (f"{r['no']}R（{r['post'][11:16]}発走、{'初版' if rev == 1 else '修正版 Rev' + str(rev)}）で {got} の情報がありません。"
            f"キンタローが無いレースは参考扱い（REFERENCE-RENDERED）になります。{state}。{hint}同じ組み合わせの欠落は1日1回だけ通知します。")


def race_feeds_present(feeds, no):
    """feeds_present は日単位の辞書が空でないかで決まり、別Rにだけ供給された feed も「あり」になる（司令部3 12/11 §3(D)）。
    当該R（str(no)）の値が空でない feed だけを返す。レース別でない値（dict 以外）は空でなければ「あり」。"""
    out = []
    for k, v in (feeds or {}).items():
        x = v.get(str(no)) if isinstance(v, dict) else v
        if x:
            out.append(k)
    return out


def production_receipt(reg):
    """司令部3 2026-12-13（Drive q-1195）§1 P0-2：凍結の Receipt に、その時点の本番の版名と設定の指紋を明示する（記録のみ）。

    engine.RULESET（evaluation.ruleset）はコードの算式の名前で、自動昇格した本番の設定（MKT50 等）を含まないため、
    個票・Receipt だけでは新旧の本番を区別できなかった。registry の production.version と、challengers.config_sha
    （BASE の config_sha と同じ指紋）を書く。失敗しても予想は止めない。
    """
    rec = {'production_version': None, 'production_config_sha': None}
    try:
        import challengers
        prod = (reg or {}).get('production') or {}
        rec['production_version'] = prod.get('version')
        rec['production_config_sha'] = challengers.config_sha(prod.get('config') or {})
    except Exception:
        pass
    return rec


def freeze_receipt(day, key, rev, card, moisture, feeds, no, horses=None, race_name=None):
    """司令部3 2026-12-10（Drive q-1151）§5：影の凍結に、レース・有効Rev・算式の版・発走前入力の指紋を結びつける（記録のみ）。
    BASE と候補は同じ shadow.json から読むので、対の照合（registry.pair_receipt_reasons）にそのまま使える。
    失敗しても予想は止めない（指紋が None になり、照合では未認証として数える）。"""
    import hashlib
    rec = {'race_id': f'{day}:{key}', 'revision': rev, 'formula_sha': None, 'input_sha': None}
    try:
        import formula_ledger
        rec['formula_sha'] = formula_ledger.build()['formula_sha']
    except Exception:
        pass
    try:
        sub = {k: (v.get(str(no)) if isinstance(v, dict) else v) for k, v in (feeds or {}).items()}
        body = json.dumps({'card': card, 'moisture': moisture, 'feeds': sub}, sort_keys=True, ensure_ascii=False, default=str)
        rec['input_sha'] = hashlib.sha256(body.encode()).hexdigest()
    except Exception:
        pass
    # 司令部3 2026-12-11（Drive q-1153）§3(A)(B)：指紋の作用域を広げる（記録のみ。formula_sha・input_sha の意味と対の照合は不変）。
    #  constants_all_sha … engine・derive・tickets の全定数（formula_sha に漏れる SECOND_EVAL 等を含む）
    #  implementation_sha … engine・derive・tickets・source・challengers のソース
    #  derived_input_sha … source.build_horses の出力（NAR 履歴・騎手集計・race_name の差を含む派生入力。本番の設定で作ったもの）
    rec.update(constants_all_sha=None, implementation_sha=None, derived_input_sha=None, race_name=race_name,
               feeds_present_race=race_feeds_present(feeds, no))
    try:
        import formula_ledger
        b = formula_ledger.build()
        rec['constants_all_sha'], rec['implementation_sha'] = b['constants_all_sha'], b['implementation_sha']
    except Exception:
        pass
    if horses is not None:
        try:
            body = json.dumps(horses, sort_keys=True, ensure_ascii=False, default=str)
            rec['derived_input_sha'] = hashlib.sha256(body.encode()).hexdigest()
        except Exception:
            pass
    return rec


def ticket_sha(tk):
    """券面の指紋。馬単が無い券面（本番の三連複・三連単）は従来と同じ値（[trio, exact]）。"""
    body = [tk['trio'], tk['exact']] + ([[list(e) for e in tk['exacta']]] if tk.get('exacta') else [])
    return hashlib.sha256(json.dumps(body).encode()).hexdigest()


def _has_exacta(out, key, r):
    try:
        eff = '.rev2' if r.get('effective') == 'rev2' else ''
        return bool(json.loads((out / f'R{key}{eff}.json').read_text())['tickets'].get('exacta'))
    except (OSError, ValueError, KeyError):
        return False


def _scratched(rec):
    nos = {x['no'] for x in rec['evaluation']['rows']}
    return nos


def change_ledger(r1, r2):
    """直前見直しの変更台帳（11/22 ばんえい反省 ChatGPT P0-4、証拠のみ）：初版と見直しの各馬の騎手・馬体重・人気・
    オッズと出走の有無を before/after で残す。Rev2 にするかどうかの判定（reasons）には使わない。"""
    rows1 = {x['no']: x for x in r1['evaluation']['rows']}
    rows2 = {x['no']: x for x in r2['evaluation']['rows']}
    diffs = []
    for no in sorted(set(rows1) | set(rows2)):
        a, b = rows1.get(no), rows2.get(no)
        if a is None or b is None:
            diffs.append({'no': no, 'field': 'runner', 'before': a is not None, 'after': b is not None})
            continue
        for f in ('jockey', 'body_weight', 'pop', 'odds'):
            if f in a and f in b and a.get(f) != b.get(f):
                diffs.append({'no': no, 'field': f, 'before': a.get(f), 'after': b.get(f)})
    kinds = sorted({d['field'] for d in diffs})
    return {'rev1_frozen_at': r1.get('frozen_at'), 'rev2_received_at': r2.get('frozen_at'),
            'fields_compared': ['runner', 'jockey', 'body_weight', 'pop', 'odds'],
            'changed': kinds, 'jockey_changes': [d for d in diffs if d['field'] == 'jockey'],
            'diffs': diffs, 'evidence_only': True}


def _moisture_dec(m):
    """水分値を十進で読む（n423 / #824）。bool・非数値・非有限は None。"""
    if isinstance(m, bool) or not isinstance(m, (int, float, str)):
        return None
    try:
        d = Decimal(str(m))
    except (InvalidOperation, ValueError):
        return None
    return d if d.is_finite() else None


def ban_mg(m1, m2):
    """BAN-MG (spec 第5章): 水分差0.8ポイント以上、または乾燥帯↔湿った帯の横断。
    n423 (#824): 差は十進で比べる（2.4−1.6 が二進浮動小数で 0.7999… になり閾値を下回る漏れを防ぐ）。定義は変えない。"""
    d1, d2 = _moisture_dec(m1), _moisture_dec(m2)
    b1, b2 = engine.moisture_band(m1), engine.moisture_band(m2)
    return (d1 is not None and d2 is not None and abs(d2 - d1) >= Decimal('0.8')) or ({b1, b2} == {'DRY', 'WET'})


def check10(reader, q, key, out, hist):
    """直前見直し (発走10分前, 地方版 checkpoint10 と同じ型): 出馬表(取消・馬体重・オッズ)と水分ボンバーの馬場水分を取り直して
    再計算し、券面・出走馬・水分帯・区分のどれかが変わったときだけ修正版(Rev2)を保存・配信する。Rev1は残す。
    BAN-MG (spec 第5章): 水分差0.8ポイント以上または乾燥帯↔湿った帯の横断は、修正版をペーパー扱いにする。"""
    r = q['races'][key]
    rec = {'started_at': now_jst().isoformat()}
    r['check10'] = rec
    try:
        r1 = json.loads((out / f'R{key}.json').read_text())
        r2 = predict(reader, q, key, out, hist, rev=2)
        if r2 is None or r.get('state') == 'ABANDONED':           # 中止告知: Rev2 を作らず送らない（Owner 2026-12-07 決定3）
            rec.update(decision='CALLED_OFF (中止告知。Rev2・配信・オッズ取得をしない)', finished_at=now_jst().isoformat())
            log(out, 'CHECK10', key, rec['decision'])
            return
        r2 = json.loads(json.dumps(r2, ensure_ascii=False, default=str))
        reasons = []
        if _scratched(r1) != _scratched(r2):
            reasons.append('出走馬の変更（取消・除外）')
        m1, m2 = r1.get('moisture'), r2.get('moisture')
        b1, b2 = engine.moisture_band(m1), engine.moisture_band(m2)
        mg = ban_mg(m1, m2)
        if b1 != b2:
            reasons.append(f'馬場水分の区分変化 {m1}%→{m2}%')
        if r1['evaluation']['marks'] != r2['evaluation']['marks']:
            reasons.append('印の変化（馬体重・オッズ反映）')
        t1 = (sorted(map(tuple, r1['tickets']['trio'])), sorted(map(tuple, r1['tickets']['exact'])),
              sorted(map(tuple, r1['tickets'].get('exacta') or [])))
        t2 = (sorted(map(tuple, r2['tickets']['trio'])), sorted(map(tuple, r2['tickets']['exact'])),
              sorted(map(tuple, r2['tickets'].get('exacta') or [])))
        if t1 != t2:
            reasons.append('券面の変化')
        if r1['tickets']['formality'] != r2['tickets']['formality']:
            reasons.append(f"区分の変化 {render.formality_label(r1['tickets']['formality'])}→"
                           f"{render.formality_label(r2['tickets']['formality'])}")
        try:
            rec['changes'] = change_ledger(r1, r2)
        except Exception as e:                                    # evidence only: never blocks the T-10 check
            rec['changes'] = {'error': f'{type(e).__name__}:{str(e)[:80]}'}
        rec.update(reasons=reasons, moisture=[m1, m2], ban_mg=mg,
                   points=[r1['tickets']['points'], r2['tickets']['points']])
        if not reasons:
            rec['decision'] = 'KEEP_REVISION_1 (変更なし)'
        elif now_jst() >= datetime.fromisoformat(r['post']) - timedelta(minutes=CUTOFF):
            rec['decision'] = 'KEEP_REVISION_1 (締切に間に合わない)'
        else:
            r.update(effective='rev2', frozen_at_rev2=r2.get('frozen_at'),
                     rev1={k: r.get(k) for k in ('ticket_sha256', 'points', 'formality', 'moisture', 'frozen_at')},
                     ticket_sha256=r2['ticket_sha256'], points=r2['tickets']['points'],
                     formality=r2['tickets']['formality'], moisture=m2, paper=bool(mg))
            rec['decision'] = 'REVISION_2' + ('_PAPER (BAN-MG)' if mg else '')
            deliver(q, key, out, rev=2, reasons=reasons)
            if not r.get('delivered_rev2'):                       # n424 (#823): 記録のみ。到達不明の Rev2 を残す
                rec['rev2_delivery_unconfirmed'] = r.get('delivery_error') or 'NO_RECEIPT'
    except RK.SourceStop:
        raise
    except Exception as e:                                       # Rev1 stays valid and delivered
        rec['decision'] = f'KEEP_REVISION_1 (CHECK_FAILED:{type(e).__name__}:{str(e)[:100]})'
        if r.get('effective') == 'rev2':                          # n424 (#823): 判定 KEEP と有効版 Rev2 の食い違いを記録（値は変えない）
            rec['effective_conflict'] = 'REV2_EFFECTIVE_BUT_CHECK_FAILED'
            if not r.get('delivered_rev2'):
                rec['rev2_delivery_unconfirmed'] = r.get('delivery_error') or 'NOT_ATTEMPTED'
    rec['finished_at'] = now_jst().isoformat()
    log(out, 'CHECK10', key, rec['decision'], rec.get('reasons'))
    fetch_odds(reader, q, key, out)


def check10_missed(reader, q, key, out, now, post):
    """P0 (12/06 R9 反省): 実行の空白で直前見直しの時間帯（発走10分前〜6分前）を丸ごと逃したとき、黙って飛ばさずに記録する。
    Rev1 がそのまま有効（券面・印は変えない）。発走前なら組合せオッズ（証拠のみ）だけは取りに行き、反省会の投資割れ分析を欠かさない。"""
    r = q['races'][key]
    r['check10'] = {'decision': 'MISSED_WINDOW (直前見直しの時間帯に実行が無かった。Rev1 が有効)',
                    'at': now.isoformat(), 'window': [(post - timedelta(minutes=CHECK10)).isoformat(),
                                                      (post - timedelta(minutes=CUTOFF + 1)).isoformat()]}
    log(out, 'CHECK10_MISSED', key)
    if now < post:
        fetch_odds(reader, q, key, out)


def fetch_odds(reader, q, key, out):
    """発走10分前の見直しの後（配信の後）に、三連複・三連単の組合せ別オッズを取得して保存する（証拠：安すぎる買い目の検知、
    反省会の投資割れ分析）。本番の券面は変えない。"""
    r = q['races'][key]
    if r.get('odds_at') or r.get('state') == 'ABANDONED':
        return
    try:
        res, audit = {}, {}
        kinds = (('sanrenfuku', False, 3), ('sanrentan', True, 3))
        if _has_exacta(out, key, r):                              # 馬単を買う券面のときだけ（本番の三連複・三連単だけなら取得しない）
            kinds += (('umatan', True, 2),)
        for kind, ordered, size in kinds:
            at = now_jst().isoformat()
            html = reader.client.get(f"/odds/{kind}/RACEID/{r['rid']}")
            res[kind] = {'-'.join(map(str, c)): o for c, o in source.parse_odds_rank(html, ordered, size).items()}
            audit[kind] = source.odds_rank_audit(html)       # B5 n264: 件数照合・途中切れ検出の材料（証拠のみ）
            # n505（Drive HQ3_LOCAL_CP057）: get() は 61 秒間隔の待ちを含むので、要求開始と受信完了を券種ごとに残す
            audit[kind].update(requested_at=at, received_at=now_jst().isoformat())
        dump(out / f'R{key}.odds.json', {'fetched_at': now_jst().isoformat(), 'post': r['post'], **res, 'audit': audit})
        r['odds_at'] = now_jst().isoformat()
        log(out, 'ODDS', key, len(res['sanrenfuku']), len(res['sanrentan']))
    except RK.SourceStop:
        raise
    except Exception as e:
        log(out, 'ODDS_FAIL', key, f'{type(e).__name__}:{str(e)[:120]}')


def deliver(q, key, out, rev=1, reasons=None):
    issue = os.environ.get('KM_BAN_DELIVERY_ISSUE')
    r = q['races'][key]
    if r.get('state') == 'ABANDONED':                             # 中止告知の後は送らない（Owner 2026-12-07 決定3）
        log(out, 'SKIP_CALLED_OFF', key, f'deliver rev{rev}')
        return
    if not issue or (rev == 1 and r.get('delivered')) or (rev == 2 and r.get('delivered_rev2')):
        return
    sfx = '' if rev == 1 else '.rev2'
    text = (out / f'R{key}{sfx}.md').read_text()
    head = '' if rev == 1 else ('【修正版 Rev2' + ('・ペーパー（馬場水分の変化）' if r.get('paper') else '') + '】'
                                + '／'.join(reasons or []) + '\n\n')
    img = ''
    try:   # Owner 2026-11-25 15:58: ばんえいも画像カード（黄）。失敗しても文字だけで配信
        from runtime.local_autopilot import mail_card
        rec = json.loads((out / f'R{key}{sfx}.json').read_text())
        saved = mail_card.LABEL                                   # 札も ISSUE-DECLARED-FORMAL／REFERENCE-RENDERED（Owner 2026-12-07 決定9）
        mail_card.LABEL = dict(saved, **render.CARD_LABEL)
        try:
            img = mail_card.card_line(mail_card.ban_card(rec, 'Revision 2' if rev == 2 else ''),
                                      f"output_ban/{out.name}/cards/R{key}{sfx}.png", REPO)
        finally:
            mail_card.LABEL = saved
    except Exception:
        img = ''
    try:   # 画像カード（地方版 mail_card）は三連複・三連単しか載せないので、馬単のある券面は文字だけで配信する
        if json.loads((out / f'R{key}{sfx}.json').read_text())['tickets'].get('exacta'):
            img = ''
    except (OSError, ValueError, KeyError):
        pass
    body = (f"### 🐴 帯広{r['no']}R {r['post'][11:16]}発走｜{render.formality_label(r['formality'])}{'｜修正版' if rev == 2 else ''}\n\n{img}{head}```\n{text}```\n"
            f"<sub>ケイバメトリクスばんえい v4.0-BAN 自動予想。凍結 {(r.get('frozen_at_rev2') if rev == 2 else r['frozen_at'])[11:19]}／券面SHA `{r['ticket_sha256'][:12]}`"
            f"／未較正（確率・EVではありません）</sub>")
    def _delivery_clock():
        # Supplemental local evidence only. Do not synthesize the remote time.
        try:
            return now_jst().isoformat(timespec='microseconds')
        except Exception:
            return None

    try:                                                         # n424 (#823): 送信直前に時刻を取り直して記録のみ（送信は止めない）
        if now_jst() >= datetime.fromisoformat(r["post"]) - timedelta(minutes=CUTOFF):
            r['send_after_cutoff' if rev == 1 else 'send_after_cutoff_rev2'] = now_jst().isoformat()
            log(out, 'SEND_AFTER_CUTOFF', key, f'rev{rev}')
    except (KeyError, TypeError, ValueError):
        pass
    _delivery_begin = _delivery_clock()
    try:
        c = post_issue_comment(issue, {'body': body})
        _delivery_end = _delivery_clock()
        if rev == 1:
            r.update(delivered=c['created_at'], delivery_url=c['html_url'])
        else:
            r.update(delivered_rev2=c['created_at'], delivery_url_rev2=c['html_url'])
        r['delivery_clock' if rev == 1 else 'delivery_clock_rev2'] = {
            'started_at': _delivery_begin, 'returned_at': _delivery_end,
            'remote_created_at': c['created_at'], 'rev': rev,
            'frozen_at': r.get('frozen_at' if rev == 1 else 'frozen_at_rev2'),
            'ticket_sha256': r.get('ticket_sha256'),
        }
        log(out, 'DELIVERED' if rev == 1 else 'DELIVERED_REV2', key, c['html_url'])
    except Exception as e:                                       # recorded, retried next tick until cutoff
        r['delivery_error'] = f'{type(e).__name__}:{str(e)[:100]}'
        log(out, 'DELIVERY_FAIL', key, r['delivery_error'])


def first_failure(tk, order):
    w, s, t = order[:3]
    tri = tuple(sorted((w, s, t)))
    if str(w) not in {str(n) for n in tk['terminal']}:          # JSON keys are strings
        return 'ROLE'
    if tri not in set(map(tuple, tk['trio'])):
        return 'PAIR-P3-TERMINAL' if any(set((w, s)) <= set(x) for x in tk['trio']) else 'HEAD-P2-TERMINAL'
    if tk['exact'] and (w, s, t) not in set(map(tuple, tk['exact'])):
        return 'EXACT'
    return 'NONE'


def settle_race(reader, q, key, out):
    r = q['races'][key]
    html = reader.result_page(r['rid'])
    res = ST.parse_result(html)
    ns = source.result_non_starters(html)                         # 取消・除外は返還（競走中止ではない）
    if ns:
        res['non_starters'] = sorted(set(res.get('non_starters') or []) | set(ns))
        res['did_not_finish'] = [n for n in (res.get('did_not_finish') or []) if n not in ns]
    if res is None:
        return
    eff = '.rev2' if r.get('effective') == 'rev2' else ''
    rec = json.loads((out / f'R{key}{eff}.json').read_text())
    tk = rec['tickets']
    trio_pay = res['payouts'].get('TRIO', {})
    ex_pay = res['payouts'].get('TRIFECTA', {})
    ea_pay = res['payouts'].get('EXACTA', {})                    # 馬単（同着は払戻表の全組を見る）

    gone = set(res.get('non_starters') or [])               # 取消・除外 after the freeze: those tickets are refunded

    def ret(t):
        return (sum(trio_pay.get(tuple(x), 0) for x in t['trio']) + sum(ex_pay.get(tuple(e), 0) for e in t['exact'])
                + sum(ea_pay.get(tuple(e), 0) for e in t.get('exacta') or []))

    def eff_stake(t):                                            # 返還控除後の有効投資（FNB 第178条と同じ定義）
        return 100 * sum(1 for c in list(t['trio']) + list(t['exact']) + list(t.get('exacta') or []) if not (gone & set(c)))
    back = ret(tk)
    stake = eff_stake(tk)
    refund = tk['points'] * 100 - stake
    audit = None
    if eff:                                                      # Rev1 vs Rev2 (地方版 rev_audit と同じ比較)
        t1 = json.loads((out / f'R{key}.json').read_text())['tickets']
        audit = {'rev1_stake': eff_stake(t1), 'rev1_return': ret(t1), 'rev2_stake': stake, 'rev2_return': back,
                 'rev1_ffl': first_failure(t1, res['order']), 'rev2_ffl': first_failure(tk, res['order'])}
    out_res = {'order': res['order'], 'payouts': {k: {'-'.join(map(str, c)): y for c, y in v.items()}
                                                   for k, v in res['payouts'].items()},
               'stake': stake, 'return': back, 'refund': refund, 'non_starters': sorted(gone),
               'did_not_finish': sorted(res.get('did_not_finish') or []),          # 競走中止: 出走扱い・返還なし
               'pfs': round(100 * back / stake, 1) if stake else None,
               'first_failure_layer': first_failure(tk, res['order']), 'formality': r.get('formality'),
               'effective_revision': 2 if eff else 1, 'paper': bool(r.get('paper')), 'rev_audit': audit,
               # n424 (#823): 記録のみ（精算・PFS は変えない）。Rev2 の配信受領が無いものは証拠上の保留として分けて数えられるように
               'rev2_delivery': (('CONFIRMED' if r.get('delivered_rev2') else 'UNCONFIRMED') if eff else None),
               'settled_at': now_jst().isoformat()}
    dump(out / f'R{key}.result.json', out_res)
    r.update(state='SETTLED', pfs=out_res['pfs'], ffl=out_res['first_failure_layer'])
    log(out, 'SETTLED', key, res['order'][:3], 'PFS', out_res['pfs'], out_res['first_failure_layer'])


def report(q, out):
    L = [f"# 帯広 {q['day']} ばんえい自動予想（v4.0-BAN）", '', '| R | 発走 | 状態 | 点数 | 区分 | 配信 | 直前見直し | PFS | 最初の断線 |',
         '|---|---|---|---|---|---|---|---|---|']
    st = sk = 0
    for k, r in sorted(q['races'].items()):
        L.append(f"| {r['no']} | {r['post'][11:16]} | {r['state']} | {r.get('points', '')} | {render.formality_label(r['formality']) if r.get('formality') else ''} | "
                 f"{'済' if r.get('delivered') else ''} | {'修正版' if r.get('effective') == 'rev2' else ('変更なし' if r.get('check10') else '')} | "
                 f"{r.get('pfs', '')} | {r.get('ffl', '')} |")
        p = out / f'R{k}.result.json'
        if p.exists():
            d = json.loads(p.read_text())
            st += d['stake']
            sk += d['return']
    if st:
        L += ['', f"投資 {st:,}円／払戻 {sk:,}円／回収率 {100 * sk / st:.1f}%（100円均等・未較正）"]
    (out / 'README.md').write_text('\n'.join(L) + '\n')


class LazyHist(dict):
    """NAR ledger is read only when a race is actually predicted (the worker calls tick every loop)."""
    def __init__(self, d):
        super().__init__()
        self.d, self.loaded = d, False

    def get(self, k, default=None):
        if not self.loaded:
            self.update(source.nar_history(self.d))
            self.loaded = True
        return super().get(k, default)


ALERT_ERR_N = 3          # 同じレースで連続3回の失敗 → 警告
ALERT_SETTLE_MIN = 60    # 発走60分後になっても精算できていない → 警告


def alert(q, out, kind, key, msg):
    """異常を配信Issueへ1回だけ知らせる（同じ種類・同じレースは重ねない）。失敗しても本処理は止めない。"""
    seen = q.setdefault('alerts', {})
    tag = f'{kind}:{key}'
    if tag in seen:
        return False
    seen[tag] = now_jst().isoformat()
    log(out, 'ALERT', tag, msg)
    issue = os.environ.get('KM_BAN_DELIVERY_ISSUE')
    if issue:
        try:
            post_issue_comment(issue,
                {'body': f'### ⚠️ ばんえい自動運用の警告｜{kind}｜{key}\n\n{msg}\n\n<sub>自動監視（run.alert）。同じ種類・同じレースは1回だけ通知します。</sub>'})
        except Exception as e:
            log(out, 'ALERT_POST_FAIL', tag, f'{type(e).__name__}:{str(e)[:100]}')
    return True


def watch(q, out, now):
    """レース別の未完了監視：締切超過・連続失敗・精算遅れ・反省失敗を警告する。"""
    for key, r in q['races'].items():
        post = datetime.fromisoformat(r['post'])
        if r['state'] == 'MISSED_DEADLINE':
            alert(q, out, 'MISSED_DEADLINE', key, f"{r['no']}R（{r['post'][11:16]}発走）の予想が締切までに作れませんでした。最後のエラー: {r.get('last_error') or 'なし（実行が止まっていた可能性）'}")
        if r.get('err_n', 0) >= ALERT_ERR_N:
            alert(q, out, 'REPEATED_ERROR', key, f"{r['no']}R で {r['err_n']} 回連続して失敗しています: {r.get('last_error')}")
        if r['state'] == 'PREDICTION_COMPLETE' and not r.get('delivered') and now >= post - timedelta(minutes=CUTOFF):
            alert(q, out, 'NOT_DELIVERED', key, f"{r['no']}R の予想は作成済みですが締切までに配信できませんでした: {r.get('delivery_error')}")
        if (r.get('effective') == 'rev2' and not r.get('delivered_rev2') and r['state'] != 'ABANDONED'
                and now >= post - timedelta(minutes=CUTOFF)):    # n424 (#823): 有効版 Rev2 の配信受領が無いまま締切
            alert(q, out, 'REV2_NOT_DELIVERED', key, f"{r['no']}R の修正版 Rev2 は有効版ですが締切までに配信の受領を確認できませんでした: {r.get('delivery_error') or '送信記録なし'}（精算は Rev2、証拠上は保留として分けて数えます）")
        if str((r.get('check10') or {}).get('decision', '')).startswith('MISSED_WINDOW'):
            alert(q, out, 'CHECK10_MISSED', key, f"{r['no']}R（{r['post'][11:16]}発走）の直前見直し（発走10分前）の時間帯に実行がありませんでした（ランナーの停止・遅れの疑い）。Rev1 が有効です。")
        if r['state'] == 'PREDICTION_COMPLETE' and now >= post + timedelta(minutes=ALERT_SETTLE_MIN):
            alert(q, out, 'SETTLE_LATE', key, f"{r['no']}R は発走{ALERT_SETTLE_MIN}分後でも精算できていません: {r.get('last_error') or '結果待ち'}")
    for k in ('REVIEW_FAIL', 'IMPROVE_FAIL'):
        if q.get(k.lower()):
            alert(q, out, k, 'day', q[k.lower()])


REDISCOVER_EVERY_MIN = 60    # 空のキューを確認し直す間隔（楽天1回＝61秒の間隔の中で1時間に1回）
REDISCOVER_UNTIL_HOUR = 20   # 帯広の最終レースは 20時台。それ以降は確認し直さない


def needs_rediscover(q, now):
    """空のキュー（今日の帯広が見つからなかった）を確認し直す時刻か。確認の時刻が無い古いキューも確認し直す。"""
    if q.get('races') or now.hour >= REDISCOVER_UNTIL_HOUR:
        return False
    at = q.get('discovered_at')
    return not at or now - datetime.fromisoformat(at) >= timedelta(minutes=REDISCOVER_EVERY_MIN)


def tick(day, out, reader, hist):
    qp = out / 'queue.json'
    q = json.loads(qp.read_text()) if qp.exists() else discover(reader, day, out)
    if needs_rediscover(q, now_jst()):
        q = discover(reader, day, out)
    now = now_jst()
    if q['races']:
        try:   # 主催者の中止告知を、送信・再計算・再試行の前に確かめる（Owner 2026-12-07 決定3）
            if calloff_probe(reader, q, out, now):
                dump(qp, q)
        except RK.SourceStop as e:
            log(out, 'SOURCE_HOLD', 'calloff', e)
        except Exception as e:
            log(out, 'CALLOFF_PROBE_FAIL', day, f'{type(e).__name__}:{str(e)[:160]}')
        reader = CalloffReader(reader, q, out)
        w = pre_window_wait(q, now_jst())
        if w:
            log(out, 'PRE_WINDOW_WAIT', f'{w}s')
            time.sleep(w)
    # P0 (11/21 反省): 締切の近い予想・配信・直前見直しを先に終え、既走レースの精算はその後に回す
    for phase in ('urgent', 'settle'):
        for key, r in sorted(q['races'].items(), key=lambda kv: kv[1]['post']):
            post = datetime.fromisoformat(r['post'])
            now = now_jst()
            try:
                if phase == 'urgent':
                    if r['state'] == 'DISCOVERED' and post - timedelta(minutes=PRED_FROM) <= now < post - timedelta(minutes=CUTOFF + 1):
                        predict(reader, q, key, out, hist)
                        dump(qp, q)
                    if r['state'] == 'PREDICTION_COMPLETE' and not r.get('delivered') and now < post - timedelta(minutes=CUTOFF):
                        deliver(q, key, out)
                    if (r['state'] == 'PREDICTION_COMPLETE' and r.get('delivered') and not r.get('check10')
                            and post - timedelta(minutes=CHECK10) <= now < post - timedelta(minutes=CUTOFF + 1)):
                        check10(reader, q, key, out, hist)
                    elif (r['state'] == 'PREDICTION_COMPLETE' and r.get('delivered') and not r.get('check10')
                            and now >= post - timedelta(minutes=CUTOFF + 1)):
                        check10_missed(reader, q, key, out, now, post)
                    if r['state'] == 'DISCOVERED' and now >= post - timedelta(minutes=CUTOFF + 1):
                        r['state'] = 'MISSED_DEADLINE'
                        log(out, 'MISSED_DEADLINE', key)
                elif r['state'] == 'PREDICTION_COMPLETE' and now >= post + timedelta(minutes=RESULT_AFTER):
                    if _urgent_soon(q, now) or _local_urgent():   # a prediction window opens soon: settle later
                        break
                    settle_race(reader, q, key, out)
            except RK.SourceStop as e:
                log(out, 'SOURCE_HOLD', key, e)
                break
            except Exception as e:                               # one race never stops the day
                r['last_error'] = f'{type(e).__name__}:{str(e)[:160]}'
                r['err_n'] = r.get('err_n', 0) + 1
                log(out, 'ERROR', key, r['last_error'])
            else:
                r.pop('err_n', None)
            dump(qp, q)
    n_set = sum(1 for r in q['races'].values() if r['state'] == 'SETTLED')
    if n_set and (q.get('reviewed_n') != n_set or not q.get('review_done') or review_stale(out, q)):
        try:
            import review
            fin = review.daily(out, q)
            q['reviewed_n'] = n_set
            if fin and not q.get('review_done'):
                q['review_done'] = now_jst().isoformat()
                log(out, 'REVIEW_DONE', 'daily_summary.md')
                try:                                             # 改善の仕組み: 昇格・戻す・引退・新候補
                    import registry
                    ev_ = registry.step(out.parent, log=lambda *a: log(out, *a))
                    q['improve'] = [list(e[:2]) for e in ev_]
                    review.forward_oos_md(out.parent)            # 候補の内容・状態を step の後の registry で書き直す（B8 n335）
                except Exception as e:
                    q['improve_fail'] = f'{type(e).__name__}:{str(e)[:160]}'
                    log(out, 'IMPROVE_FAIL', q['improve_fail'])
        except Exception as e:                                   # the review never stops the day
            q['review_fail'] = f'{type(e).__name__}:{str(e)[:160]}'
            log(out, 'REVIEW_FAIL', q['review_fail'])
        dump(qp, q)
    try:
        watch(q, out, now_jst())
        dump(qp, q)
    except Exception as e:
        log(out, 'WATCH_FAIL', f'{type(e).__name__}:{str(e)[:160]}')
    report(q, out)
    return q


def review_stale(out, q):
    """精算済みなのに反省カード（review/R*.card.md）が無いレースがあれば True。
    ランナーはジョブの開始時に main を取り出したまま最長5時間半動くので、日中にマージした反省の改修
    （例：11/29 19:01 の PR #535）がその日の反省に入らないことがある（11/29 は card.md・primary・condition・
    個別条件の成績が出なかった）。新しいコードで動いた最初の tick で daily() をやり直して自分で直す。
    昇格・戻す（registry.step）は review_done の初回だけなので、やり直しで二重に動かない。"""
    rd = out / 'review'

    def stale(k):
        if not (rd / f'R{k}.card.md').exists():
            return True
        try:                                          # card.md だけ作り直され review.json が旧い（11/29）場合も
            rv = json.loads((rd / f'R{k}.review.json').read_text())
        except (OSError, ValueError):
            return True
        return not (rv.get('primary') and rv.get('condition'))
    return any(r.get('state') == 'SETTLED' and stale(k) for k, r in q['races'].items())


def _urgent_soon(q, now, within=3):
    """True when a race needs its prediction or 直前見直し within `within` minutes (a 楽天 fetch is ~61 s)."""
    for r in q['races'].values():
        post = datetime.fromisoformat(r['post'])
        if r['state'] == 'DISCOVERED' and now < post - timedelta(minutes=CUTOFF + 1) \
                and post - timedelta(minutes=PRED_FROM + within) <= now:
            return True
        if (r['state'] == 'PREDICTION_COMPLETE' and r.get('delivered') and not r.get('check10')
                and post - timedelta(minutes=CHECK10 + within) <= now < post - timedelta(minutes=CUTOFF + 1)):
            return True
    return False


def _local_urgent(lead=60):
    """True when the workflow says a LOCAL T-10 window opens within `lead` s (KM_LOCAL_URGENT_AT, epoch s).
    Only settlements wait for it; ばんえい predictions and 直前見直し keep their priority (地方 水沢11R 12/14)."""
    try:
        at = int(os.environ.get('KM_LOCAL_URGENT_AT') or 0)
    except ValueError:
        return False
    return bool(at) and time.time() >= at - lead


def _window_seconds(q, now):
    """次のばんえいの締切のある仕事（予想の窓 T-35・直前見直しの窓 T-10）が開くまでの秒数（無ければ None）。
    地方版と同じランナーで順番に回すため、ばんえいの番が10〜24分空くと直前見直しの窓（T-10〜T-6）を逃す
    （2026-12-13 は12R中11Rで MISSED_WINDOW）。ワークフローがこの値で地方の処理の時間を区切る。"""
    best = None
    for r in q.get('races', {}).values():
        post = datetime.fromisoformat(r['post'])
        if now >= post - timedelta(minutes=CUTOFF + 1):
            continue
        if r['state'] == 'DISCOVERED':
            at = post - timedelta(minutes=PRED_FROM)
        elif r['state'] == 'PREDICTION_COMPLETE' and not r.get('check10'):
            at = post - timedelta(minutes=CHECK10)
        else:
            continue
        sec = max(0.0, (at - now).total_seconds())
        best = sec if best is None else min(best, sec)
    return best


def due_in(q, now):
    """待機は切り上げて窓の直前で終わらせない（#900）。"""
    remaining = _window_seconds(q, now)
    return None if remaining is None else math.ceil(remaining)


PRE_WINDOW_WAIT = 5   # 秒。ばんえいの処理が窓の開く直前（5秒以内）に始まったら、開くまで待ってから回す


def pre_window_wait(q, now):
    """窓（予想 T-35・直前見直し T-10）が PRE_WINDOW_WAIT 秒以内に開くなら、その秒数（それ以外は 0）。
    2026-12-28 は処理が窓の1秒前に始まって何もせずに終わり、次の実行まで約10分空いた。"""
    d = due_in(q, now)
    return d if d is not None and 0 < d <= PRE_WINDOW_WAIT else 0


# 司令部 2026-12-18 P0-1：ばんえいの処理と保存の後、共通ワークフローは地方の予定（--pending）だけを見て、
# 過去データの補完（最大420秒）・夜の再推定・次の実行への引き継ぎ（新しい実行が立ち上がるまで数分の空白）に入る。
# ばんえいの直前見直しの窓（T-10〜T-6）は4分しかないので、これらがばんえいの次の締切に重なると逃す。
# guard() はばんえいの次の締切から、補完に使ってよい秒数・引き継ぎを待つか・夜の再推定をしてよいかを返す。
GUARD = {'loop_overhead': 300,     # 補完の後のループの残り（待ち 120秒・次の地方の処理の最低 60秒・余裕）
         'min_backfill': 120,      # これより短い補完はしない
         'backfill_max': 420,      # 共通ワークフローの補完の上限
         'handoff_gap': 1500,      # 引き継ぎの空白（立ち上げ・データ取得）より先に窓が来るなら待つ（25分）
         'refit_clear': 1800}      # 夜の再推定はばんえいの次の締切が30分以上先のときだけ


def guard_state(qp, now, *, precise=False):
    """('NONE'|'QUEUE_MISSING'|'READ_ERROR'|'DUE', 秒数 or None)。キュー未取得・読取失敗・期限作業なしを区別する。"""
    if not qp.exists():
        return 'QUEUE_MISSING', None
    try:
        q = json.loads(qp.read_text())
        if not isinstance(q, dict) or not isinstance(q.get('races'), dict):
            raise ValueError('races')                         # 開催なしの日も races は空の辞書で書く。無い・null は読取失敗（#805）
        d = _window_seconds(q, now) if precise else due_in(q, now)
    except (OSError, AttributeError, ValueError, KeyError, TypeError):
        return 'READ_ERROR', None
    return ('NONE', None) if d is None else ('DUE', d)


def guard(state, due):
    """(補完に使ってよい秒数, 引き継ぎを待つ 0/1, 夜の再推定をしてよい 0/1)。
    READ_ERROR は分からないので補完・再推定をしない（引き継ぎは強制の時刻まで待つ）。
    QUEUE_MISSING は、毎ループ補完より前にばんえいの処理が走ってキューを作るので、その後も無い＝ばんえいの処理が
    楽天の確認の前で失敗した（開催日かどうか分からない）。読取失敗と同じく安全側にする（司令部 12/18 P0-A）。
    開催が無いと確認できた日は、空のキュー（races が空）が書かれて NONE になる。"""
    g = GUARD
    if state in ('READ_ERROR', 'QUEUE_MISSING'):
        return 0, 1, 0
    if state != 'DUE':
        return g['backfill_max'], 0, 1
    # 補完は確実に残る秒数に限定。引継ぎ・再推定の判定は丸める前の残り時間を使う。
    room = math.floor(due) - g['loop_overhead']
    bf = min(g['backfill_max'], room) if room >= g['min_backfill'] else 0
    return bf, int(due <= g['handoff_gap']), int(due >= g['refit_clear'])


def done(q):
    return all(r['state'] in ('SETTLED', 'MISSED_DEADLINE', 'ABANDONED') for r in q['races'].values())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--day', default=now_jst().strftime('%Y-%m-%d'))
    ap.add_argument('--loop', action='store_true')
    ap.add_argument('--until', default='23:50')
    ap.add_argument('--due-in', action='store_true', help='次の締切のある仕事までの秒数を出すだけ（取得・書き込みなし）')
    ap.add_argument('--budget-in', action='store_true', help='次の窓までの作業可能秒数（切り捨て）。待機は --due-in')
    ap.add_argument('--guard', action='store_true',
                    help='「状態 秒数 補完の秒数 引き継ぎを待つ 夜の再推定」を1行で出すだけ（取得・書き込みなし）')
    a = ap.parse_args()
    out = Path(os.environ.get('KM_BAN_OUT', HERE / 'output')) / a.day
    if a.due_in or a.budget_in:
        qp = out / 'queue.json'
        st, d = guard_state(qp, now_jst(), precise=a.budget_in)
        if d is not None and a.budget_in:
            d = math.floor(d)
        # 読めないときは「すぐではないが近いかもしれない」として地方の処理を短めに区切る（300秒 → 地方は150秒）
        print(300 if st == 'READ_ERROR' else (99999 if d is None else d))
        return
    if a.guard:
        st, d = guard_state(out / 'queue.json', now_jst(), precise=True)
        bf, hold, refit = guard(st, d)
        # 表示は従来どおり待機用の整数。判定は未丸め。
        print(st, 99999 if d is None else math.ceil(d), bf, hold, refit)
        return
    out.mkdir(parents=True, exist_ok=True)
    # share the LOCAL throttle state when both autopilots run in one worker (one >=61 s budget for 楽天)
    reader = RK.Reader(Path(os.environ.get('KM_BAN_SOURCE_STATE', out.parent / 'source_state.json')))
    hist = LazyHist(os.environ.get('KM_BAN_NAR_DIR'))
    log(out, 'START', a.day)
    end = datetime.strptime(f"{a.day} {a.until}", '%Y-%m-%d %H:%M').replace(tzinfo=JST)
    while True:
        q = tick(a.day, out, reader, hist)
        if not a.loop or not q['races'] or done(q) or now_jst() >= end:
            break
        time.sleep(60)
    log(out, 'STOP', 'races', len(q['races']))


if __name__ == '__main__':
    main()
