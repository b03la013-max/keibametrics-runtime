"""人気混合（MARKET_W）の十進同点の監査 — 2026-12-22 Drive 精読（HQ3_BAN_CP013 B13_837・GitHub #837）。

engine._rank は勝・連の順位を (1-w)*素点順位 + w*人気 の浮動小数で並べ直す。w=0.3 では 7r+3p が整数で等しい
2頭でも 4.5 と 4.499999999999999 のように差が出て、同点なら入力順という解釈と違う順になり、W・P2 の BUY（上位4）の
集合まで変わることがある（架空8頭で確認）。w=0.5 と市場なしでは浮動小数が正確なので起きない。

ここでは同じ行から「浮動小数の順」と「十進（有理数）で比べて同点は入力順」の順を作り、食い違いだけを記録する。
どちらが正しい定義かは決めない（Owner 判断 OD-BAN-20261222-MKT-DECIMAL）。本番・候補の順位・券面は変えない。
MARKET_W の段だけを再現し、その後の MARKET_W_CLOSE・MARKET_W_PLACE・NEP の並べ替えは対象外。
"""
from fractions import Fraction

RANKS = (('win_score', 'win_rank'), ('place_score', 'place_rank'))
BUY_TOP = 4
FEATURE_DAY = '2026-12-22'      # 計測器の導入日（#838 → main 8029fd30）。これより前の記録には計測そのものが無い


def _raw_order(rows, key):
    return sorted(range(len(rows)), key=lambda i: -rows[i][key])      # engine と同じ安定ソート（同点は入力順）


def decimal_ties(rows, w):
    """rows: engine.evaluate の ev['rows']（入力順、win_score/place_score/pop を持つ）。w: そのときの MARKET_W。
    食い違いのある順位ごとに {'rank','float_order','exact_order','buy_float','buy_exact','buy_changed'} を返す。
    混合が行われない条件（w が 0・人気の欠けがある）や食い違いが無いときは []。"""
    if not w or not rows or not all(r.get('pop') for r in rows):
        return []
    wf, we = float(w), Fraction(str(w))
    out = []
    for score, name in RANKS:
        if any(r.get(score) is None for r in rows):
            continue
        raw = [0] * len(rows)
        for k, i in enumerate(_raw_order(rows, score)):
            raw[i] = k + 1
        idx = range(len(rows))
        f_ord = sorted(idx, key=lambda i: (1 - wf) * raw[i] + wf * rows[i]['pop'])
        e_ord = sorted(idx, key=lambda i: (1 - we) * raw[i] + we * Fraction(str(rows[i]['pop'])))
        if f_ord == e_ord:
            continue
        nos_f = [rows[i]['no'] for i in f_ord]
        nos_e = [rows[i]['no'] for i in e_ord]
        bf, be = sorted(nos_f[:BUY_TOP]), sorted(nos_e[:BUY_TOP])
        out.append({'rank': name, 'market_w': wf, 'float_order': nos_f, 'exact_order': nos_e,
                    'buy_float': bf, 'buy_exact': be, 'buy_changed': bf != be})
    return out


# ---- 計測状態の区分（2026-12-22 Drive 精読 HQ3_BAN_CP015 CLAUDE_HANDOFF 1）------------------------------------
# 「差なし」の無記録が、機能導入前・測定成功（差なし）・前提なし（混合しない／人気の欠け）・検査不能と見分けられない。
# 新しい記録には decimal_tie_status を必ず書き、古い記録は record_status で読み分ける。記録のみ・本番と券面は不変。
STATUSES = ('CHECKED_DIFF', 'CHECKED_NONE', 'NO_MARKET', 'INPUT_MISSING', 'CHECK_UNAVAILABLE')


def check_status(rows, w, ties=None):
    """decimal_ties が例外なく返ったときの状態。ties: その戻り値。"""
    if ties:
        return 'CHECKED_DIFF'
    if not w:
        return 'NO_MARKET'
    if not rows or not all(r.get('pop') for r in rows):
        return 'INPUT_MISSING'
    return 'CHECKED_NONE'


def record_status(summary, day=None):
    """保存済みの候補要約 1件（challengers.run_all の値）→ 計測状態。
    新形式は decimal_tie_status をそのまま。旧形式（キーなし）は day が導入日より前なら PRE_FEATURE、
    decimal_tie があれば CHECKED_DIFF、それ以外は差なしと前提なしを区別できない NO_DIFF_LEGACY。
    候補そのものが失敗した行は CANDIDATE_ERROR。"""
    s = summary or {}
    if s.get('decimal_tie_status'):
        return s['decimal_tie_status']
    if 'error' in s:
        return 'CANDIDATE_ERROR'
    if day and str(day)[:10] < FEATURE_DAY:
        return 'PRE_FEATURE'
    if s.get('decimal_tie'):
        return 'CHECKED_DIFF'
    return 'NO_DIFF_LEGACY'


def status_counts(records):
    """records: [(day, {candidate: summary})] → {candidate: {status: 件数}}（反省会の物差し用の集計）。"""
    out = {}
    for day, cands in records:
        for cid, s in (cands or {}).items():
            st = record_status(s, day)
            out.setdefault(cid, {})
            out[cid][st] = out[cid].get(st, 0) + 1
    return out
