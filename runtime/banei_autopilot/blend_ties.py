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
