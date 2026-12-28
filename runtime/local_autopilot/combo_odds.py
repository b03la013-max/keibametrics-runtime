"""B10 n461 (Drive KM_LOCAL_20261225_47R 反省 P0): 地方の発走前 組合せオッズの記録（証拠のみ）.

T-10 見直し（CHECK10）が終わった後、発走前に楽天の人気順一覧（三連単・三連複・馬単）を取得して
output/<day>/odds/<key>.combo.json に保存する。ばんえい run.fetch_odds / source.parse_odds_rank と同じ情報源・同じ読み方。

本番の券面・印・締切・署名・配信・精算は一切変えない。取得できなかった券種は欠測のまま（0 で埋めない）。
楽天への要求は 61 秒間隔なので、他の競走の T-10 見直しの窓が近い時・発走後・tick の残り時間が少ない時は
次の券種を取りに行かずに止める（止めた理由を記録）。環境変数 KM_LOCAL_COMBO_ODDS=0 で無効。
"""
import hashlib
import os
import re

KINDS = (('sanrentan', True, 3), ('sanrenfuku', False, 3), ('umatan', True, 2))
# 読み取りの上限（バイト）。12/28 の実測で三連単 1,301行＝2.66MB（大井6R）、16頭立ての三連単 3,360行は約7MB で、
# 共通の 3MB では途中で切れて INVALID になった（大井1R）。証拠の取得だけで使う（予想の情報源の取得は 3MB のまま）。
MAX_BYTES = {'sanrentan': 9_000_000, 'sanrenfuku': 3_000_000, 'umatan': 3_000_000}


def enabled():
    return os.environ.get('KM_LOCAL_COMBO_ODDS', '1') != '0'


def parse_odds_rank(html, ordered, size=3):
    """楽天 /odds/sanrenfuku|sanrentan|umatan/ の人気順一覧（tbody.rank: 順位・組番・オッズ）→ {(a,b,c): odds}.
    三連複は昇順タプル、三連単・馬単（size=2）は着順どおり。発売前（0.0・空）は除く。（banei source と同じ）"""
    out = {}
    html = html or ''
    i = html.find('<tbody class="rank">')
    body = html[i:html.find('</tbody>', i)] if i >= 0 else ''
    for combo, odds in re.findall(r'<td>\s*\d+\s*</td>\s*<td>\s*([\d\-→]+)\s*</td>\s*<td[^>]*>\s*<span[^>]*>\s*([\d.,]+)\s*</span>', body):
        nums = tuple(int(x) for x in re.split(r'[-→]', combo) if x)
        try:
            o = float(odds.replace(',', ''))
        except ValueError:
            continue
        if len(nums) == size and o > 0:
            out[nums if ordered else tuple(sorted(nums))] = o
    return out


def odds_rank_audit(html):
    """取得完全性の材料（バイト長・sha256・tbody の有無と閉じ・行数）。本文は保存しない。（banei source と同じ）"""
    html = html or ''
    raw = html.encode('utf-8', 'replace')
    i = html.find('<tbody class="rank">')
    j = html.find('</tbody>', i) if i >= 0 else -1
    body = html[i:j] if i >= 0 and j >= 0 else (html[i:] if i >= 0 else '')
    return {'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest(), 'tbody_found': i >= 0,
            'tbody_closed': i >= 0 and j >= 0, 'html_closed': '</html>' in html[-2000:].lower(),
            'rows': len(re.findall(r'<tr[\s>]', body))}


def classify(audit, parsed):
    """n477 の区分（欠測・一部欠測・不正）を組合せオッズにも：
    MISSING（取得なし）／INVALID（一覧が無い・読めた組が0）／PARTIAL（途中切れ・行数より読めた組が少ない）／OK。
    PARTIAL は発売前の 0.0 行や票なしの行でも起き得る（不正とは扱わない）。"""
    if audit is None:
        return 'MISSING'
    if not audit.get('tbody_found') or parsed == 0:
        return 'INVALID'
    if not audit.get('tbody_closed') or not audit.get('html_closed') or parsed < audit.get('rows', 0):
        return 'PARTIAL'
    return 'OK'


def fetch(client, rid, stop=None, now=None, admitted=None, receipt=None):
    """券種ごとに取得。stop() が理由の文字列を返したら次の券種を取りに行かない。
    例外は外に出さない（SourceStop を含む。保留時間の設定は既存の Client の規則どおり）。戻り値：保存用の dict。"""
    now = now or (lambda: None)
    res = {'kinds': {}, 'odds': {}, 'audit': {}, 'stopped': None}
    for kind, ordered, size in KINDS:
        why = stop() if stop else None
        if why:
            res['stopped'] = why
            break
        path = f'/odds/{kind}/RACEID/{rid}'
        try:
            if hasattr(client, '_allowed') and not client._allowed(path):
                res['kinds'][kind] = 'MISSING'
                res['stopped'] = 'ROBOTS_DISALLOWED'
                break
            # Recheck after the reader has applied the site's current crawl delay.
            why = admitted() if admitted else None
            if why:
                res['stopped'] = why
                break
            at = now()
            large = getattr(client, 'get_large', None)
            html = large(path, MAX_BYTES[kind]) if callable(large) else client.get(path)
            received = now()
        except Exception as exc:  # noqa: BLE001 — SourceStop included: evidence fetch never stops the tick here
            res['kinds'][kind] = 'MISSING'
            res['stopped'] = f'{type(exc).__name__}:{str(exc)[:120]}'
            break
        # get() can wait for a previous request and can complete after the post.
        aud = odds_rank_audit(html)
        aud.update(requested_at=at, received_at=received, fetched_at=received)
        res['audit'][kind] = aud
        why = receipt(at, received) if receipt else None
        if why:
            aud['rejected'] = why
            res['stopped'] = why
            break
        got = parse_odds_rank(html, ordered, size)
        res['odds'][kind] = {'-'.join(map(str, c)): o for c, o in got.items()}
        res['kinds'][kind] = classify(aud, len(got))
    for kind, _, _ in KINDS:
        res['kinds'].setdefault(kind, 'MISSING')
    return res
