"""影の候補式（Shadow challengers）— Owner 2026-11-21 20:24 承認「仮説→比較→未知のレースで検証→採用」、
22:43 承認「条件を満たせば自動昇格（悪化したら自動で戻す）」→ registry.py が登録・昇格・引退・新候補の生成を行う。

本番の予想（BASE）と同じ入力・同じ時刻で、事前登録した候補式でも予想して保存する（買わない・配信しない）。
結果確定後に review.py が、同じ物差しで BASE と比べる。採用は R30/R100 の節目で Owner が判断し、
試して落とした候補も消さずに残す（PREREG の status を REJECTED にするだけ）。
"""
import contextlib
import copy
import json
from pathlib import Path

import blend_ties
import derive
import engine
import tickets

PREREG = {
    'registered_at': '2026-11-21T20:30+09:00',
    'baseline': 'BASE',
    'metrics': ['winner_win_rank', 'winner_top1', 'winner_top3', 'top3_in_place5', 'honmei_top3',
                'trio_hit', 'exact_hit', 'stake', 'return', 'pfs', 'pfs_ex_top1', 'by_moisture_band'],
    'decision': 'R30: 順位の物差し（勝ち馬の評価順位・捕捉率）で方向を見る。R100以上: 回収率も併せて Owner が採否。'
                '単日・少数での採用はしない。候補を増やすときは新しい登録日で追加し、既存の候補は書き換えない。',
    'candidates': {
        'BASE':     {'what': '本番（現行式）', 'status': 'PRODUCTION'},
        'SBO0':     {'what': '水分ボンバー比率 0%（自前指数のみ）', 'patch': {'SBO_SHARE': 0.0}, 'status': 'SHADOW'},
        'SBO60':    {'what': '水分ボンバー比率 60%', 'patch': {'SBO_SHARE': 0.6}, 'status': 'SHADOW'},
        'BSI_EQ':   {'what': 'BSI 3指数を等重み（1/3ずつ）', 'patch': {'BSI_W': {'recent': 1/3, 'track': 1/3, 'avg': 1/3}}, 'status': 'SHADOW'},
        'BSI_REC':  {'what': 'BSI 近走重視 0.50/0.30/0.20', 'patch': {'BSI_W': {'recent': 0.5, 'track': 0.3, 'avg': 0.2}}, 'status': 'SHADOW'},
        'NOPOS':    {'what': 'キンタロー丸数字（仮の読み方）を使わない＝MPA/BRSなし', 'nopos': True, 'status': 'SHADOW'},
        'CUTS_ALT': {'what': '仮の基準の別案（Hペース=逃げ3頭以上、障害巧者=上位15%）',
                     'cuts': {'pace_H_front_min': 3, 'jockey_top_share': 0.15}, 'status': 'SHADOW'},
        'MKT30':    {'what': '人気を順位に30%混ぜる', 'patch': {'MARKET_W': 0.3}, 'status': 'SHADOW'},
        'MKT50':    {'what': '人気を順位に50%混ぜる', 'patch': {'MARKET_W': 0.5}, 'status': 'SHADOW'},
        'PICKS':    {'what': 'キンタロー推奨ボックス（COM・記者2名）の入った数×1.5をTPIに足す（新聞の見立て）',
                     'patch': {'PICKS_W': 1.5}, 'status': 'SHADOW', 'registered': '2026-11-21T22:40+09:00'},
        'TRACKFIT': {'what': 'キンタローの軽馬場/重馬場評価を当日の水分帯で TPI に反映（A+3/B+1.5/D-1.5/E-3）',
                     'patch': {'TRACKFIT_W': {'A': 3.0, 'B': 1.5, 'C': 0.0, 'D': -1.5, 'E': -3.0}}, 'status': 'SHADOW',
                     'registered': '2026-11-21T22:40+09:00'},
        'AXIS2':    {'what': '三連複を◎○2頭軸＋◎抜き○ライン（同じ30点上限）。本命1頭集中の代替構成',
                     'tpatch': {'FORCE_TRIO_AXIS': 2}, 'status': 'SHADOW', 'registered': '2026-11-21T22:20+09:00'},
    },
}


@contextlib.contextmanager
def _patched(mod, attrs):
    old = {k: getattr(mod, k) for k in attrs}
    try:
        for k, v in attrs.items():
            setattr(mod, k, v)
        yield
    finally:
        for k, v in old.items():
            setattr(mod, k, v)


def _summary(ev, tk):
    rows = ev['rows']
    return {'win_order': [r['no'] for r in sorted(rows, key=lambda r: r['win_rank'])],
            'place_order': [r['no'] for r in sorted(rows, key=lambda r: r['place_rank'])],
            'honmei': ev.get('honmei'), 'marks': ev.get('marks'),
            # 司令部3 2026-12-16 P0-2：2着・3着の評価を候補ごとに測るため、役割の集合と2着・3着の列の並びも凍結する
            # （SECOND_SPLIT は複勝順位を変えないので top3_in_place5 では違いが出ない。記録のみ・券面不変）
            'roles': {k: [r['no'] for r in rows if r.get(f'role_{k.lower()}')] for k in ('W', 'P2', 'P3')},
            'second_order': [r['no'] for r in sorted(rows, key=lambda r: (r.get('second_rank') or r['place_rank'], r['place_rank']))],
            'third_order': [r['no'] for r in sorted(rows, key=lambda r: (r.get('third_rank') or r['place_rank'], r['place_rank']))],
            'trio': tk['trio'], 'exact': tk['exact'], 'points': tk['points'], 'shape': tk.get('shape'),
            **({'exacta': tk['exacta'], 'single': tk.get('single')} if 'exacta' in tk else {})}


def config_sha(cfg):
    """候補の設定の指紋（発走前に凍結した影の券が、登録した設定と同じものかを後から確かめる）。"""
    import hashlib
    return hashlib.sha256(json.dumps(cfg or {}, sort_keys=True, ensure_ascii=False, default=str).encode()).hexdigest()[:16]


def config_of(c):
    """候補の設定（コードの既定値からの差分）: patch=engine, tpatch=tickets, cuts=derive.CUTS, nopos=丸数字を使わない."""
    return {k: c[k] for k in ('patch', 'tpatch', 'cuts', 'nopos') if c.get(k)}


def effective_config(c, production=None):
    """候補の実効設定（2026-12-12 帯広反省会 P0、MKT50 昇格の直後に発見）。
    候補の config は「本番からの差分」として本番の設定の上に重ねる（patch・tpatch・cuts はキーごとに候補が上書き、nopos は
    どちらかが真なら真）。以前は候補の config をコード既定値からの絶対設定として当てていたため、本番が MKT50（MARKET_W=0.5）に
    昇格すると、人気を混ぜない候補（KCP_ABLATE_*・SINGLE_*・NEP_TRIM 等）はすべて「候補の狙い＋本番の変更を外す」の比較になり、
    その候補が昇格すると本番の変更が黙って消える状態だった。本番が {} の間は結果が変わらない（過去の指紋もそのまま）。
    戻し用の PREV（guard_of のある候補）は昇格前の本番そのものなので絶対設定のまま。"""
    c = c or {}
    cfg = c.get('config') if 'config' in c else config_of(c)
    cfg = copy.deepcopy(cfg or {})
    prod = production or {}
    if c.get('guard_of') or c.get('absolute') or not prod:
        return cfg
    out = copy.deepcopy(prod)
    for k in ('patch', 'tpatch', 'cuts'):
        if cfg.get(k):
            out[k] = dict(out.get(k) or {}, **cfg[k])
    if cfg.get('nopos'):
        out['nopos'] = True
    return out


@contextlib.contextmanager
def applied(cfg):
    """Apply a full config (engine / tickets / derive.CUTS / nopos) for the duration of the block."""
    cfg = cfg or {}
    mods = dict(cfg.get('patch') or {})
    if cfg.get('nopos'):
        mods.update(mpa=lambda past: None, brs=lambda past: None)
    with _patched(engine, mods), _patched(tickets, cfg.get('tpatch') or {}), \
            _patched(derive, {'CUTS': dict(derive.CUTS, **(cfg.get('cuts') or {}))}):
        yield


def run_all(race, rebuild, candidates=None, production=None):
    """race: the production race dict (horses built under the production config). rebuild() -> horses rebuilt
    under the currently applied derive.CUTS. candidates: {id: entry with config}; default PREREG. Returns
    {candidate: summary}; never raises."""
    cands = candidates if candidates is not None else PREREG['candidates']
    prod_cuts = (production or {}).get('cuts') or {}
    out = {}
    for cid, c in cands.items():
        if c.get('status') in ('REJECTED', 'RETIRED'):
            continue
        cfg = effective_config(c, production)              # 本番の上に候補の差分を重ねる（2026-12-12 P0）
        if cid == 'BASE':
            cfg = production or {}
        try:
            rc = dict(race, horses=copy.deepcopy(race['horses']))
            with applied(cfg):
                if (cfg.get('cuts') or {}) != prod_cuts:
                    rc['horses'] = rebuild()
                    rc['pace'] = derive.race_pace(rc['horses'])
                ev = engine.evaluate(rc)
                out[cid] = dict(_summary(ev, tickets.compile_race(ev)), config_sha=config_sha(cfg))
                try:                                             # 2026-12-22 #837：十進同点の食い違いを記録のみ
                    dt = blend_ties.decimal_ties(ev['rows'], engine.MARKET_W)
                    if dt:
                        out[cid]['decimal_tie'] = dt
                    # 2026-12-22 CP015 引継ぎ1：差なし・混合なし・人気の欠けを無記録のままにしない
                    out[cid]['decimal_tie_status'] = blend_ties.check_status(ev['rows'], engine.MARKET_W, dt)
                except Exception:                                # 2026-12-22 CP014 B14_C838：計測できなかったことを
                    out[cid]['decimal_tie_status'] = 'CHECK_UNAVAILABLE'   # 「差なし」と区別して残す（例外本文は書かない）
        except Exception as e:                                   # a challenger never stops production
            out[cid] = {'error': f'{type(e).__name__}:{str(e)[:120]}'}
    return out


# ---- 結果既知の参考値（2026-12-02 開催の無い日の作業）------------------------------------------------
# 新しい候補を登録する前に、過去の全開催日の公開 R*.json（発走前に凍結した evaluation の合成値）から
# 「順位づけの段階（engine._rank 以降）と券面（tickets）」だけを候補の設定で計算し直し、BASE と同じ物差しで比べる。
# 生の入力（会員向けの新聞・指数の値）を使わないので、TPI より前の段階を変える候補（SBO_SHARE・BSI_W・CUTS・nopos 等）は
# 計算できない（REPLAYABLE に無い設定は None を返す）。結果を見たあとの値なので、前向きの比較・昇格には数えない。
REPLAYABLE = {'patch': {'MARKET_W', 'MARKET_W_PLACE', 'MARKET_W_CLOSE', 'MARKET_CLOSE_STRUCTS', 'PICKS_W', 'TRACKFIT_W', 'SCORE',
                       'NO_HONMEI_MAJORITY_IGNORE', 'NO_HONMEI_IGNORE_ALL', 'SECOND_EVAL', 'NEP_RULE', 'SECOND_P3_SAME_COUNT', 'COMP_W',
                       'BENTER_CL'},
              'tpatch': None}                                   # tpatch（券面の規則）はすべて再計算できる


def replayable(cfg):
    cfg = cfg or {}
    if cfg.get('cuts') or cfg.get('nopos'):
        return False
    return all(k in REPLAYABLE['patch'] for k in (cfg.get('patch') or {}))


def replay(rec, cfg):
    """公開の R*.json 1レース分 → (evaluation, tickets) を候補の設定で計算し直す。攻略条項の区分の旗（本命禁止・最低▲・
    PHV 等）は凍結時の値をそのまま使う（engine._rules は生の BSI を要するため再計算しない）。"""
    ev0 = rec['evaluation']
    rows = copy.deepcopy(ev0['rows'])
    race = {'moisture': rec.get('moisture'), 'pace': rec.get('pace'),
            'young': bool(rows) and all((r.get('age') or 0) == 2 for r in rows)}
    cw0 = dict(engine.COMP_W)                  # 凍結時の重み（本番は 11/21 から全成分 1.0 のまま）
    with applied(cfg), _patched(engine, {'_rules': lambda rows, race: None}):
        retune_tpi(rows, cw0, engine.COMP_W)
        engine._rank(rows, race)
        for r in rows:                     # _rank は本命禁止を ADF・障害未確認から作り直すので、凍結時の 5-2・MOP・POF を戻す
            if r.get('force_down') or r.get('mop') or r.get('pof'):
                r['no_honmei'] = True
        ev = dict(ev0, rows=rows, **engine._race_level(rows, race))
        tk = tickets.compile_race(ev)
    return ev, tk


# 2026-12-11 (e)：TPI の各項は行にそのまま凍結されている（engine.evaluate の rows：bta＝bta_adj、mpa・brs・wda・
# front_bonus・jbr・adf・bwl・cci・cpu）ので、COMP_W を変える候補は「TPI ＋ Σ(新しい重み−凍結時の重み)×項」で
# 計算し直せる（BSI は TPI の中に残るので生の値は要らない）。TPI が無い馬（BSI なし）は中立のまま。
COMP_ROW_KEY = {'bta': 'bta', 'mpa': 'mpa', 'brs': 'brs', 'wda': 'wda', 'front': 'front_bonus', 'jbr': 'jbr',
                'adf': 'adf', 'bwl': 'bwl', 'cci': 'cci', 'cpu': 'cpu'}


def retune_tpi(rows, cw_old, cw_new):
    if cw_old == cw_new:
        return rows
    for r in rows:
        if r.get('tpi') is None:
            continue
        d = sum((cw_new.get(k, 1.0) - cw_old.get(k, 1.0)) * (r.get(col) or 0) for k, col in COMP_ROW_KEY.items())
        r['tpi'] = round(r['tpi'] + d, 2)
    return rows


def _pay(tk, pay):
    tr = sum(pay.get('TRIO', {}).get('-'.join(map(str, x)), 0) for x in tk['trio'])
    ex = sum(pay.get('TRIFECTA', {}).get('-'.join(map(str, x)), 0) for x in tk['exact'])
    ea = sum(pay.get('EXACTA', {}).get('-'.join(map(str, x)), 0) for x in tk.get('exacta') or [])
    return tr, ex, ea


def ticket_identity(tk):
    """券面の同一性の鍵（B5 n445）：(三連複＝組内も昇順の集合, 三連単＝向きを保った集合, 馬単＝向きを保った集合)。
    列挙順は的中・払戻を左右しないので無視する。精算・順位・本番の券面には使わない（比較の数え方だけ）。"""
    return (sorted(tuple(sorted(g)) for g in tk.get('trio') or []),
            sorted(map(tuple, tk.get('exact') or [])),
            sorted(map(tuple, tk.get('exacta') or [])))


def _metrics(ev, tk, res):
    w, s, t = res['order'][:3]
    wo = [r['no'] for r in sorted(ev['rows'], key=lambda r: r['win_rank'])]
    po = [r['no'] for r in sorted(ev['rows'], key=lambda r: r['place_rank'])]
    tr, ex, ea = _pay(tk, res.get('payouts') or {})
    return {'winner_win_rank': wo.index(w) + 1 if w in wo else None,
            'top3_in_place5': sum(1 for n in (w, s, t) if n in po[:5]),
            'second_in_p2': any(r['no'] == s and r.get('role_p2') for r in ev['rows']),
            'third_in_p3': any(r['no'] == t and r.get('role_p3') for r in ev['rows']),
            'winner_in_w': any(r['no'] == w and r.get('role_w') for r in ev['rows']),
            'trio_hit': tr > 0, 'exact_hit': ex > 0, 'stake': tk['points'] * 100, 'return': tr + ex + ea,
            # B5 n445（2026-12-22 Drive 精読 HQ3_BAN_CP016 B16_ARCHIVES）：券面の同一性は賭式ごとの集合で見る。
            # 三連単の記載順だけ違う同じ券面（当時の影記録 1,104対中52対）を「変更」と数えず、三連複は組内も正規化、
            # 馬単・三連単の組の向きは保つ。馬単だけ違う券面を同じと見なさないよう馬単も含める（記録・比較のみ）。
            'tickets': ticket_identity(tk),
            'shape': (len(tk['trio']), len(tk['exact']), len(tk.get('exacta') or []), tk['points'] * 100)}


def reference_races(root, *, read_audit=None):
    """過去の全開催日の精算済みレース: [(day, key, rec, result)]（直前見直しが効いたレースは Rev2 の券面）。"""
    # The opt-in LTR replay counts exclusions before the in-memory pair audit.
    # No changes to the default sample, registry, or revision selection.
    strict = read_audit is not None

    def count(key):
        if strict:
            read_audit[key] = read_audit.get(key, 0) + 1

    out = []
    for d in sorted(p for p in Path(root).iterdir() if p.is_dir() and p.name[:2] == '20'):
        try:
            q = json.loads((d / 'queue.json').read_text())
        except (OSError, ValueError):
            count('queue_error')
            continue
        if strict and not (isinstance(q, dict) and isinstance(q.get('races'), dict)):
            count('bad_queue')
            continue
        for k, r in sorted((q.get('races') or {}).items()):
            count('enumerated')
            if strict and not (len(k) == 2 and k.isascii() and k.isdigit() and 1 <= int(k) <= 12
                               and isinstance(r, dict) and r.get('effective', 'rev1') in ('rev1', 'rev2')):
                count('bad_entry')
                continue
            eff = '.rev2' if r.get('effective') == 'rev2' else ''
            p, rp = d / f'R{k}{eff}.json', d / f'R{k}.result.json'
            if not p.exists() or not rp.exists():
                count('file_missing')
                continue
            try:
                rec, res = json.loads(p.read_text()), json.loads(rp.read_text())
            except (OSError, ValueError) as error:
                if not strict and isinstance(error, OSError):
                    raise
                count('read_error')
                continue
            if strict:
                order = res.get('order') if isinstance(res, dict) else None
                if (not isinstance(order, list) or len(order) < 3
                        or any(type(n) is not int or not 1 <= n <= 10 for n in order[:3])
                        or len(set(order[:3])) != 3):
                    count('bad_result')
                    continue
                ev = rec.get('evaluation') if isinstance(rec, dict) else None
                if not (isinstance(ev, dict) and isinstance(ev.get('rows'), list) and ev['rows']):
                    count('bad_evaluation')
                    continue
                rev = 2 if eff else 1
                if any(type(v) is not int or v != rev
                       for v in (rec.get('revision', rev), res.get('effective_revision', rev))):
                    count('revision_conflict')
                    continue
            if len(res.get('order') or []) >= 3 and (rec.get('evaluation') or {}).get('rows'):
                count('read')
                out.append((d.name, k, rec, res))
    return out


def reference(root, cfg, base_cfg=None, where=None, production=None, keep_rows=False):
    """結果既知の参考値（前向きの比較・昇格には数えない）。BASE も同じ再計算で並べる（再計算の誤差を両方に同じに入れる）。
    where(rec, ev_base) -> bool で、狙いの条件のレースだけの集計も返す。
    production（registry の本番 config）を渡すと、BASE＝本番、候補＝本番の上に候補の差分を重ねた実効設定で比べる
    （影の運用 run_all と同じ物差し）。渡さないとコード既定値（人気混合なし）どうしの比較になる。
    2026-12-22 Drive 精読（HQ3_BAN_CP012 B12_PAIRING）：HONMEI_NO_BAN の登録時の参考値（177R、勝ち馬順位 3.893、
    回収 446,490→448,460円）は本番 MKT50 ではなく旧既定値どうしの比較で、本番の上では 393,270→371,490円（−21,480円）だった。
    どちらの物差しかを結果に残す（base_is_code_default・両側の config_sha）。記録のみ・本番・券面は不変。"""
    if production:
        base_cfg = base_cfg if base_cfg is not None else production
        cfg = effective_config({'config': cfg}, production)
    if not replayable(cfg) or not replayable(base_cfg):
        return None
    races = reference_races(root)
    rows = []
    for day, k, rec, res in races:
        try:
            evb, tkb = replay(rec, base_cfg or {})
            evc, tkc = replay(rec, cfg)
        except Exception:                                        # 参考値の計算は本処理に関係しない
            continue
        b, c = _metrics(evb, tkb, res), _metrics(evc, tkc, res)
        rows.append({'day': day, 'key': k, 'base': b, 'cand': c, 'differs': b['tickets'] != c['tickets'],
                     'same_stake': b['shape'] == c['shape'],         # 券種別点数と総額が同じ（同額群、CP015）
                     'target': bool(where(rec, evb)) if where else True})

    def agg(sel):
        if not sel:
            return {'races': 0}
        S = lambda side, f: sum(x[side][f] or 0 for x in sel)
        n = len(sel)
        return {'races': n, 'differs': sum(x['differs'] for x in sel),
                'winner_rank_base': round(S('base', 'winner_win_rank') / n, 3), 'winner_rank_cand': round(S('cand', 'winner_win_rank') / n, 3),
                'top3_in_place5_base': round(S('base', 'top3_in_place5') / n, 3), 'top3_in_place5_cand': round(S('cand', 'top3_in_place5') / n, 3),
                'winner_in_w': [S('base', 'winner_in_w'), S('cand', 'winner_in_w')],
                'second_in_p2': [S('base', 'second_in_p2'), S('cand', 'second_in_p2')],
                'third_in_p3': [S('base', 'third_in_p3'), S('cand', 'third_in_p3')],
                'trio_hit': [S('base', 'trio_hit'), S('cand', 'trio_hit')], 'exact_hit': [S('base', 'exact_hit'), S('cand', 'exact_hit')],
                'stake': [S('base', 'stake'), S('cand', 'stake')], 'return': [S('base', 'return'), S('cand', 'return')],
                'max_points_cand': max(x['cand']['stake'] for x in sel) // 100,
                'same_stake': _stake_group([x for x in sel if x['same_stake']]),
                'stake_changed': _stake_group([x for x in sel if not x['same_stake']])}
    out = {'note': '結果既知の参考値（公開の凍結済み合成値からの再計算）。前向きの比較・昇格には数えない',
            'base_is_code_default': not (base_cfg or {}), 'base_config_sha': config_sha(base_cfg or {}),
            'cand_config_sha': config_sha(cfg or {}),
            'all': agg(rows), 'target': agg([x for x in rows if x['target']]) if where else None}
    if keep_rows:
        out['rows'] = [{'day': x['day'], 'key': x['key'], 'same_stake': x['same_stake'],
                        'return_base': x['base']['return'], 'return_cand': x['cand']['return'],
                        'stake_base': x['base']['stake'], 'stake_cand': x['cand']['stake'],
                        # B5 n450（HQ3_BAN_CP017 CLAUDE_HANDOFF 2）：同額でも券種別の点数が違う行を見分けるための形
                        # （三連複・三連単・馬単の点数・総額）。same_stake_bridge の入口照合にだけ使う。
                        'shape_base': list(x['base']['shape']), 'shape_cand': list(x['cand']['shape'])} for x in rows]
    return out


# ---- 同額群の脱落の分解（2026-12-22 Drive 精読 HQ3_BAN_CP015 B15_SELECTION・引継ぎ2）-------------------------
# 「当時の券面（BASE）と券種別点数・総額が同じレースだけ」で候補を比べると、候補ごとに母数が変わる。
# 12/13 以降の 60R で MKT30 の浮動小数は 35R +35,060円、十進は 34R −2,730円だったが、差は三連複 14→13点で
# 同額群から外れた 12/13 2R（両方 37,790円）だけで、共通 34R の差は 0円だった。集計の符号の逆転を予測力の差と
# 読まないよう、比較できる件数・片側だけ・両側共通と、それぞれの増減額を並べる。記録のみ・本番と券面は不変。
def _stake_group(sel):
    rb, rc = sum(x['base']['return'] for x in sel), sum(x['cand']['return'] for x in sel)
    return {'races': len(sel), 'stake': sum(x['cand']['stake'] for x in sel), 'return_base': rb, 'return_cand': rc,
            'net_change': rc - rb}


def _bridge_index(ref):
    """same_stake_bridge の入口照合（B5 n450）。(行の索引 or None, 理由 or None)。"""
    if ref is None:
        return {}, None
    if not isinstance(ref, dict) or not isinstance(ref.get('rows'), list):
        return None, 'ROWS_NOT_LIST'
    rows = ref['rows']
    head = ref.get('all')
    if head is not None and (not isinstance(head, dict) or type(head.get('races')) is not int
                             or head['races'] != len(rows)):
        return None, 'HEADER_COUNT_MISMATCH'
    ix = {}
    for r in rows:
        if not isinstance(r, dict) or type(r.get('same_stake')) is not bool:
            return None, 'SAME_STAKE_NOT_BOOL'
        if any(type(r.get(k)) is not int or r[k] < 0
               for k in ('stake_base', 'stake_cand', 'return_base', 'return_cand')):
            return None, 'AMOUNT_NOT_NONNEGATIVE_INT'
        if r['same_stake'] and r['stake_base'] != r['stake_cand']:
            return None, 'SAME_STAKE_AMOUNT_DIFFERS'
        sb, sc = r.get('shape_base'), r.get('shape_cand')
        if sb is not None or sc is not None:                     # 形が残っている行（keep_rows の新しい出力）だけ照合
            if not (isinstance(sb, (list, tuple)) and isinstance(sc, (list, tuple))):
                return None, 'SHAPE_MISSING'
            # B5 n457（2026-12-22 Drive 精読 HQ3_BAN_CP018 B18_SHAPE・B18_SHAPE.diff）：形の中身も照合する。空の券種配分・
            # 型違い（真偽値・小数・文字列）・負数・要素数違い・総額と行の投資額の食い違い・総額≠100円×点数の合計が通っていた。
            for arm, shape in (('base', sb), ('cand', sc)):
                if (len(shape) != 4 or any(type(n) is not int or n < 0 for n in shape)
                        or shape[3] != r['stake_' + arm] or 100 * sum(shape[:3]) != shape[3]):
                    return None, 'SHAPE_INVALID'
            if r['same_stake'] != (list(sb) == list(sc)):
                return None, 'SAME_STAKE_SHAPE_DIFFERS'
        key = r.get('day'), r.get('key')
        if not all(isinstance(t, str) and t.strip() for t in key):
            return None, 'KEY_MISSING'
        if key in ix:
            return None, 'DUPLICATE_KEY'
        ix[key] = r
    return ix, None


def same_stake_bridge(ref_a, ref_b):
    """reference(..., keep_rows=True) の2つ（同じ BASE に対する候補 A・B）→ 同額群の分解。
    both：両方とも BASE と同額のレース（A−B の差は純粋な方式の差）、a_only・b_only：片側だけ同額のレース、
    neither：どちらも同額でないレース（同額比較からは両方外れる）。各群で件数と BASE からの増減額を返す。"""
    # B5 n450（2026-12-22 Drive 精読 HQ3_BAN_CP017 B17_INTEGRITY・B17_CANDIDATE.diff・CLAUDE_HANDOFF 2）：
    # 比較元に同じ (開催日, レース) の重複行があると後の行が勝って「OK」になり、架空の2行で差が −500円にも 0円にも
    # なった。金額の型・負値、same_stake なのに BASE と候補の投資額が違う行、券種別点数の違う行、ヘッダの件数と
    # 行数の不一致も同じ。どれかがあれば比較不成立（INVALID_REFERENCE）として理由を返す。None は空（従来どおり）。
    ia, why_a = _bridge_index(ref_a)
    ib, why_b = _bridge_index(ref_b)
    if ia is None or ib is None:
        return {'status': 'INVALID_REFERENCE', 'comparable': 0,
                'note': '同額群の比較元に重複・欠損・金額の矛盾がある（比較しない）',
                'invalid': {'a': why_a, 'b': why_b}}
    A, B = ia, ib
    # B5 n447（2026-12-22 Drive 精読 HQ3_BAN_CP016 B16_BRIDGE・CLAUDE_HANDOFF 2）：BASE の違う2つの参考値を入れると、
    # 両方に残る162Rで差0と表示されるのに BASE の額が83R・払戻が42Rで違う（架空の誤用例）。BASE の設定指紋が
    # 違えば比較不成立（CROSS_CONFIG_INVALID）とし、同じでもレースごとに BASE の投資・払戻が食い違う対は外して数える。
    sha_a, sha_b = (ref_a or {}).get('base_config_sha'), (ref_b or {}).get('base_config_sha')
    if sha_a and sha_b and sha_a != sha_b:
        return {'status': 'CROSS_CONFIG_INVALID', 'note': 'BASE の設定が違う2つの参考値は同額群の比較に使わない',
                'base_config_sha': [sha_a, sha_b], 'comparable': 0}
    common = sorted(set(A) & set(B))
    # B5 n457（HQ3_BAN_CP018 B18_SHAPE）：BASE の投資・払戻が同じでも券種別の点数が違えば同じ BASE ではない（左右の基準違い）
    mism = [k for k in common if (A[k].get('stake_base'), A[k].get('return_base'))
            != (B[k].get('stake_base'), B[k].get('return_base'))
            or (A[k].get('shape_base') is not None and B[k].get('shape_base') is not None
                and list(A[k]['shape_base']) != list(B[k]['shape_base']))]
    keys = [k for k in common if k not in set(mism)]

    def g(sel, side):
        R = A if side == 'a' else B
        return sum(R[k]['return_cand'] - R[k]['return_base'] for k in sel)
    both = [k for k in keys if A[k]['same_stake'] and B[k]['same_stake']]
    a_only = [k for k in keys if A[k]['same_stake'] and not B[k]['same_stake']]
    b_only = [k for k in keys if B[k]['same_stake'] and not A[k]['same_stake']]
    neither = [k for k in keys if not A[k]['same_stake'] and not B[k]['same_stake']]
    return {'note': '結果既知の参考値。同額群の母数の違いと方式の差を分ける（前向きの比較・昇格には数えない）',
            'status': 'BASE_MISMATCH_EXCLUDED' if mism else 'OK',
            'base_mismatch': {'races': len(mism), 'keys': [f'{d}/{k}' for d, k in mism]},
            'comparable': len(keys), 'only_in_one_reference': len(set(A) ^ set(B)),
            'a_same_stake': {'races': len(both) + len(a_only), 'net_change': g(both + a_only, 'a')},
            'b_same_stake': {'races': len(both) + len(b_only), 'net_change': g(both + b_only, 'b')},
            'both': {'races': len(both), 'net_change_a': g(both, 'a'), 'net_change_b': g(both, 'b'),
                     'a_minus_b': g(both, 'a') - g(both, 'b')},
            'a_only': {'races': len(a_only), 'net_change_a': g(a_only, 'a'), 'keys': [f'{d}/{k}' for d, k in a_only]},
            'b_only': {'races': len(b_only), 'net_change_b': g(b_only, 'b'), 'keys': [f'{d}/{k}' for d, k in b_only]},
            'neither': {'races': len(neither)}}


# ---- #606 の旧/新規則の差の一覧（B8 n336、2026-12-05 LEVEL-3 監査）----------------------------------------
# 本命禁止（5-2・MOP・POF・ADF）が出走の半数以上に付いたら禁止で◎を選ばない規則（engine.NO_HONMEI_MAJORITY_IGNORE、
# 12/05 に本番 True）について、過去の全開催日の凍結済み合成値を旧（False）・新（True）で計算し直し、◎・券面が変わる
# レースと境界（禁止の頭数／出走頭数）を並べる。結果既知の参考値で、前向きの比較・昇格には数えない。本番は不変。
def honmei_rule_diff(root):
    rows = []
    for day, k, rec, res in reference_races(root):
        try:
            evo, tko = replay(rec, {'patch': {'NO_HONMEI_MAJORITY_IGNORE': False}})
            evn, tkn = replay(rec, {'patch': {'NO_HONMEI_MAJORITY_IGNORE': True}})
        except Exception:
            continue
        n = len(evn['rows'])
        banned = sum(1 for r in evn['rows'] if r.get('no_honmei'))
        mo, mn = _metrics(evo, tko, res), _metrics(evn, tkn, res)
        rows.append({'day': day, 'key': k, 'field': n, 'banned': banned, 'majority': banned * 2 >= n,
                     'honmei_old': evo.get('honmei'), 'honmei_new': evn.get('honmei'),
                     'honmei_changed': evo.get('honmei') != evn.get('honmei'),
                     'tickets_changed': mo['tickets'] != mn['tickets'],
                     'winner': res['order'][0], 'return_old': mo['return'], 'return_new': mn['return'],
                     'stake_old': mo['stake'], 'stake_new': mn['stake']})
    ch = [r for r in rows if r['honmei_changed'] or r['tickets_changed']]
    near = [r for r in rows if not r['majority'] and r['banned'] * 2 >= r['field'] - 2]   # 半数の1頭手前まで
    return {'note': '結果既知の参考値（凍結済み合成値の再計算、#606 の旧 False／新 True）。前向きの比較・昇格には数えない',
            'races': len(rows), 'majority_races': sum(r['majority'] for r in rows),
            'changed': ch, 'near_boundary': near,
            'unexpected': [r for r in ch if not r['majority']]}   # 半数未満で変わったら規則の外の差（0 が期待）


def honmei_rule_diff_md(d):
    L = [f"# #606 本命禁止の過半数規則：旧/新の差（{d['races']}R、過半数 {d['majority_races']}R）", '', d['note'], '',
         '| 日 | R | 頭数 | 禁止 | ◎ 旧→新 | 券面の変化 | 勝ち馬 | 払戻 旧→新 |', '|---|---|---|---|---|---|---|---|']
    for r in d['changed']:
        L.append(f"| {r['day']} | {r['key']} | {r['field']} | {r['banned']} | {r['honmei_old']}→{r['honmei_new']} | "
                 f"{'あり' if r['tickets_changed'] else 'なし'} | {r['winner']} | {r['return_old']}→{r['return_new']} |")
    L += ['', f"境界の手前（禁止が半数の1頭手前まで、規則の外）：{len(d['near_boundary'])}R。"
              f"半数未満で◎・券面が変わったレース（規則の外の差、0 が期待）：{len(d['unexpected'])}R。"]
    return '\n'.join(L) + '\n'

