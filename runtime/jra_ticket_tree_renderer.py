"""Render a JRA FINAL ticket set in the 中央競馬版 買い目表記規格 (標準ツリーフォーマット).

Pure presentation: never adds, drops or re-weights a ticket. Every rendered
block is checked to expand back to exactly the FINAL ticket set, so the tree
can never show a combination that was not frozen (規格 第14項 7–9, 14).
"""
from __future__ import annotations

from collections import OrderedDict
import itertools
import json
import sys

BET_LABEL = {"WIN": "単勝", "PLACE": "複勝", "WIDE": "ワイド", "QUINELLA": "馬連",
             "EXACTA": "馬単", "TRIO": "三連複", "TRIFECTA": "三連単"}
ORDER = ("WIN", "PLACE", "WIDE", "QUINELLA", "EXACTA", "TRIO", "TRIFECTA")


class TicketTreeError(ValueError):
    pass


# 2026-12-17（Astra #753）：AKI の外部変動の表示規則 v2。
# 正式経路はゲートを final_prediction_package に入れ、外側の FINAL には持たないため、v1 は観測不足でも「外部変動 100.000」と表示した。
# v2 は検証済みパッケージの外部変動の寄与区分（UNOBSERVABLE）で判定する（初出走の LIMITED は観測不足とは限らない）。
# 既に保存した表示（read_presentation の再投影・再保存）を変えないよう、FINAL の署名時刻が AKI_GATE_RENDER_FROM 以後のものだけ v2。
AKI_GATE_RENDER_FROM = "2026-12-19T00:00:00+09:00"   # マージ時刻より後に設定する（マージが遅れる場合はその時刻以後に改める）


def _final_signed_at(final_artifact):
    from datetime import datetime
    ts = (((final_artifact.get("final_receipt") or {}).get("receipt") or {}).get("timestamp"))
    if not ts:
        return None
    try:
        return datetime.fromisoformat(str(ts).replace("Z", "+00:00"))
    except ValueError:
        return None


def aki_external_unobservable(final_artifact):
    """v2 の FINAL なら外部変動が観測不能か（bool）を返す。v1（署名時刻が無い・境界より前）なら None。"""
    from datetime import datetime
    at = _final_signed_at(final_artifact)
    if at is None or at.tzinfo is None or at < datetime.fromisoformat(AKI_GATE_RENDER_FROM):
        return None
    fpp = final_artifact.get("final_prediction_package") or {}
    outer_gate, pkg_gate = final_artifact.get("aki_information_gate"), fpp.get("aki_information_gate")
    if outer_gate is not None and pkg_gate is not None and outer_gate != pkg_gate:
        raise TicketTreeError("AKI_INFORMATION_GATE_MISMATCH")
    comps = ((((fpp.get("official_aki_package") or {}).get("components") or {}).get("external_change") or {}).get("contributions"))
    if isinstance(comps, list) and comps:
        return any((c or {}).get("category") == "UNOBSERVABLE" or (c or {}).get("external_state") == "UNOBSERVABLE" for c in comps)
    gate = pkg_gate or outer_gate or {}
    return gate.get("status") == "LIMITED" and "EXTERNAL_VARIATION_UNOBSERVABLE" in str(gate.get("reason") or "")


def _branch(items, indent=""):
    items = list(items)
    return [f"{indent}{'└─' if i == len(items) - 1 else '├─'} {x}" for i, x in enumerate(items)]


def _sorter(ranking):
    pos = {int(h): i for i, h in enumerate(ranking or [])}
    return lambda h: (pos.get(int(h), 10 ** 6), int(h))


def _uniq(seq, key):
    return sorted(dict.fromkeys(seq), key=key)


def _ordered_blocks(combos, key):
    """Split ordered combos into rectangular formations (1着 x 2着 [x 3着])."""
    blocks, remaining = [], set(combos)
    width = len(next(iter(combos))) if combos else 0
    # Whole set as one formation (頭入替) when it expands exactly.
    cols = [_uniq([c[i] for c in combos], key) for i in range(width)]
    if {p for p in itertools.product(*cols) if len(set(p)) == width} == set(combos):
        return [cols]
    by_head = OrderedDict()
    for c in sorted(combos, key=lambda c: tuple(key(x) for x in c)):
        by_head.setdefault(c[0], []).append(c)
    # Merge heads that share an identical continuation set (頭入替).
    groups = OrderedDict()
    for head, cs in by_head.items():
        tails = frozenset(c[1:] for c in cs)
        groups.setdefault(tails, []).append(head)
    for tails, heads in groups.items():
        cols = [list(heads)] + [_uniq([t[i] for t in tails], key) for i in range(width - 1)]
        expanded = {p for p in itertools.product(*cols) if len(set(p)) == width}
        target = {c for c in remaining if c[0] in heads}
        if expanded == target:
            blocks.append(cols)
            remaining -= target
            continue
        # Not rectangular: one block per (head[, second]).
        for head in heads:
            hs = sorted((c for c in remaining if c[0] == head), key=lambda c: tuple(key(x) for x in c))
            if width == 2:
                blocks.append([[head], _uniq([c[1] for c in hs], key)])
            else:
                for s in _uniq([c[1] for c in hs], key):
                    blocks.append([[head], [s], _uniq([c[2] for c in hs if c[1] == s], key)])
            remaining -= set(hs)
    if remaining:
        raise TicketTreeError("TREE_DID_NOT_COVER_TICKETS")
    return blocks


def _unordered_blocks(combos, key):
    blocks = []
    for c in sorted(combos, key=lambda c: sorted(key(x) for x in c)):
        blocks.append([[x] for x in sorted(c, key=key)])
    return blocks


def _expand(bet, cols):
    if bet in ("EXACTA", "TRIFECTA"):
        return {p for p in itertools.product(*cols) if len(set(p)) == len(cols)}
    return {tuple(sorted(p)) for p in itertools.product(*cols) if len(set(p)) == len(cols)}


def render_ticket_tree(final_artifact: dict) -> dict:
    ft = final_artifact.get("final_ticket") or {}
    tickets = ft.get("tickets") or []
    ranking = (final_artifact.get("static_prediction") or {}).get("ranking") or []
    key = _sorter(ranking)
    decision = (final_artifact.get("capital_policy_decision") or {}).get("decision")
    fpp = final_artifact.get("final_prediction_package") or {}
    lines = ["買い目"]
    official = (final_artifact.get("static_prediction") or {}).get("aki_jra_v21") or {}
    if official:
        axes = official["axes"]
        lines.append("荒れ構造（AKI-JRA v2.1）")
        lines.append(f"総合 {official['total']:.3f}／W-AKI {axes['W-AKI']:.3f}")
        lines.append(f"P2-AKI {axes['P2-AKI']:.3f}／P3-AKI {axes['P3-AKI']:.3f}")
        lines.append(f"ASI {axes['ASI']:.3f}／軸飛びリスク {100-axes['ASI']:.3f}／RSI {axes['RSI']:.3f}")
        unobs = aki_external_unobservable(final_artifact)
        if unobs is None:   # 表示規則 v1（AKI_GATE_RENDER_FROM より前に署名された FINAL）：保存済みの表示と同じ結果を保つ
            unobs = (final_artifact.get("aki_information_gate") or {}).get("status") == "LIMITED"
        if unobs:
            lines.append("外部変動：比較観測不足（平穏判定不可）")
        else:
            lines.append(f"外部変動 {axes['external_change']:.3f}／堅決着補正 {axes['solid_finish_correction']:.3f}")
    aki = (final_artifact.get("static_prediction") or {}).get("aki_jra_v2") or {}
    if aki:
        f = aki.get("formation") or {}
        lines.append("荒れ構造（AKI-JRA v2）")
        lines += _branch([
            f"{aki.get('AKI_JRA_v2'):.0f}・{aki.get('band')}・型 {f.get('heads')}-{f.get('seconds')}-{f.get('thirds')}",
            f"W-AKI {aki.get('W_AKI'):.0f}／P-AKI {aki.get('P_AKI'):.0f}／ASI {aki.get('ASI'):.0f}／RSI {aki.get('RSI'):.0f}",
        ])
    counts = OrderedDict()
    stake_total = 0
    reflattened = []
    if ft.get("no_bet") or not tickets:
        lines += _branch(["見送り"])
    by_bet = OrderedDict((b, []) for b in ORDER)
    for t in tickets:
        b = str(t.get("bet_type") or "").upper()
        if b not in by_bet:
            raise TicketTreeError(f"UNKNOWN_BET_TYPE:{b}")
        raw_stake=t.get('stake')
        if isinstance(raw_stake,bool) or not isinstance(raw_stake,int) or raw_stake<=0 or raw_stake%100:
            raise TicketTreeError('STAKE_UNIT_INVALID')
        sel = tuple(int(x) for x in t["selection"])
        expected=1 if b in ('WIN','PLACE') else 2 if b in ('WIDE','QUINELLA','EXACTA') else 3
        if len(sel)!=expected or len(set(sel))!=len(sel):
            raise TicketTreeError('SELECTION_ARITY_OR_DUPLICATE_INVALID')
        by_bet[b].append((sel, int(t.get("stake") or 0)))
        stake_total += int(t.get("stake") or 0)
    for bet, rows in by_bet.items():
        if not rows:
            continue
        combos = {s for s, _ in rows}
        if len(combos) != len(rows):
            raise TicketTreeError(f"DUPLICATE_TICKET:{bet}")
        stakes = sorted({st for _, st in rows})
        label = BET_LABEL[bet]
        if bet in ("WIN", "PLACE"):
            lines.append(label)
            lines += _branch(_uniq([s[0] for s in combos], key))
        else:
            blocks = (_ordered_blocks(combos, key) if bet in ("EXACTA", "TRIFECTA")
                      else _unordered_blocks(combos, key))
            covered = set()
            for i, cols in enumerate(blocks):
                covered |= _expand(bet, cols)
                tag = ("頭入替" if len(blocks) == 1 and len(cols[0]) > 1
                       and bet in ("EXACTA", "TRIFECTA")
                       else "本線" if i == 0 else "押さえ")
                lines.append(f"{label}（{tag}）")
                heads = (["1着", "2着", "3着"] if bet in ("EXACTA", "TRIFECTA")
                         else ["1列目", "2列目", "3列目"])
                for name, col in zip(heads, cols):
                    lines.append(name)
                    lines += _branch(col)
            want = combos if bet in ("EXACTA", "TRIFECTA") else {tuple(sorted(c)) for c in combos}
            if covered != want:
                raise TicketTreeError(f"TREE_EXPANSION_MISMATCH:{bet}")
        # Stakes are explicitly recoverable from the displayed amount, or
        # from a per-combination ledger when the portfolio has mixed stakes.
        price={s if bet in ('EXACTA','TRIFECTA') else tuple(sorted(s)):st for s,st in rows}
        expanded=combos if bet in ('WIN','PLACE') else covered
        for combo in sorted(expanded):
            norm=combo if bet in ('EXACTA','TRIFECTA') else tuple(sorted(combo))
            reflattened.append({'bet_type':bet,'selection':list(norm),'stake':price[norm]})
        if len(stakes)>1:
            lines.append('券面別投資額')
            lines += _branch([f"{'→'.join(map(str,x))}　{price[x]}円" for x in sorted(price)])
        counts[label] = (len(rows), stakes)
    if counts:
        lines.append("点数")
        lines += _branch([f"{k}　{n}点" for k, (n, _) in counts.items()]
                         + [f"合計　{sum(n for n, _ in counts.values())}点"])
        all_stakes = sorted({s for _, ss in counts.values() for s in ss})
        lines.append("1点当たり")
        lines += _branch([f"{s}円" for s in all_stakes])
        lines.append("投資額")
        lines += _branch([f"{stake_total:,}円"])
    lines.append("購入判定")
    lines += _branch(["見送り" if ft.get("no_bet") else
                      "ペーパー" if decision == "PAPER" else
                      "推奨（資金上限判定なし）" if decision == "EXECUTE_RECOMMENDATION_PORTFOLIO" else
                      "参考のみ（正式FINALではない・購入根拠にしない）" if decision == "AKI_REFERENCE_ONLY" else
                      "推奨（実購入未確認）"])
    lines.append("確率状態")
    lines += _branch(["未較正"])
    lines.append("EV")
    lines += _branch(["算出不可"])
    if str(fpp.get("validation_status") or "").upper() == "UNVALIDATED":
        lines.append("検証状態")
        lines += _branch(["未検証（オーナー承認・前向きOOS 0件）"])
    norm=lambda ts:sorted((str(t['bet_type']).upper(),tuple(t['selection']) if str(t['bet_type']).upper() in ('EXACTA','TRIFECTA') else tuple(sorted(t['selection'])),t['stake']) for t in ts)
    if norm(reflattened)!=norm(tickets):
        raise TicketTreeError('CANONICAL_TREE_STAKE_ROUNDTRIP_MISMATCH')
    return {"canonical_roundtrip_verified":True,"reflattened_tickets":reflattened,"text": "\n".join(lines), "ticket_count": len(tickets), "total_investment": stake_total}


if __name__ == "__main__":
    art = json.load(open(sys.argv[1], encoding="utf-8"))
    print(render_ticket_tree(art)["text"])
