import sys
from pathlib import Path
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime"))
from jra_ticket_tree_renderer import render_ticket_tree, TicketTreeError


def art(tickets, decision="EXECUTE_RECOMMENDATION_PORTFOLIO", no_bet=False, ranking=("4", "2", "6", "10", "1")):
    return {"static_prediction": {"ranking": list(ranking)},
            "capital_policy_decision": {"decision": decision},
            "final_prediction_package": {"validation_status": "UNVALIDATED"},
            "final_ticket": {"no_bet": no_bet, "tickets": tickets}}


def t(bet, *sel, stake=100):
    return {"bet_type": bet, "selection": list(sel), "stake": stake}


class TestTree(unittest.TestCase):
    def test_formation_exact_and_rank_order(self):
        tk = [t("EXACTA", 4, s) for s in (10, 2, 6)] + [t("EXACTA", 2, 4)]
        out = render_ticket_tree(art(tk))
        txt = out["text"]
        self.assertNotIn("①", txt)
        # Not rectangular -> per-head blocks, 本線 first, order by ranking.
        self.assertIn("馬単（本線）\n1着\n└─ 4\n2着\n├─ 2\n├─ 6\n└─ 10", txt)
        self.assertIn("馬単（押さえ）\n1着\n└─ 2\n2着\n└─ 4", txt)
        self.assertIn("合計　4点", txt)
        self.assertIn("400円", txt)
        self.assertIn("未検証", txt)

    def test_head_swap_formation(self):
        tk = [t("TRIFECTA", a, b, c) for a in (4, 2) for b in (4, 2, 6) for c in (4, 2, 6, 10)
              if len({a, b, c}) == 3]
        txt = render_ticket_tree(art(tk))["text"]
        self.assertIn("三連単（頭入替）", txt)
        self.assertIn(f"三連単　{len(tk)}点", txt)

    def test_trio_unordered_and_no_bet(self):
        txt = render_ticket_tree(art([t("TRIO", 6, 4, 2)]))["text"]
        self.assertIn("三連複（本線）\n1列目\n└─ 4\n2列目\n└─ 2\n3列目\n└─ 6", txt)
        nb = render_ticket_tree(art([], decision="PAPER", no_bet=True))["text"]
        self.assertIn("見送り", nb)

    def test_live_final_never_asserts_actual_purchase_without_evidence(self):
        # FINAL is a pre-race recommendation, never evidence of a JRA bet slip.
        tickets = [t("EXACTA", 5, 2)]
        for decision in ("EXECUTE_FULL_MEC", "EXECUTE", None):
            text = render_ticket_tree(art(tickets, decision=decision))["text"]
            self.assertIn("購入判定\n└─ 推奨（実購入未確認）", text)
            self.assertNotIn("購入判定\n└─ 実購入", text)

    def test_duplicate_rejected(self):
        with self.assertRaises(TicketTreeError):
            render_ticket_tree(art([t("EXACTA", 4, 2), t("EXACTA", 4, 2)]))


if __name__ == "__main__":
    unittest.main()


def test_mixed_stakes_are_shown_and_reflattened_with_exact_amounts():
    tickets=[t('TRIFECTA',1,2,3,stake=100),t('TRIFECTA',1,2,4,stake=300)]
    rendered=render_ticket_tree(art(tickets))
    assert rendered['canonical_roundtrip_verified']
    assert rendered['reflattened_tickets']==tickets
    assert '1→2→3　100円' in rendered['text'] and '1→2→4　300円' in rendered['text']



def _aki_art(gate_outer=None, gate_pkg=None, signed="2026-12-19T10:00:00+09:00", category=None):
    a = art([t('EXACTA', 4, 2)])
    axes = {'W-AKI': 1.0, 'P2-AKI': 1.0, 'P3-AKI': 1.0, 'ASI': 50.0, 'RSI': 1.0, 'external_change': 100.0, 'solid_finish_correction': 0.0}
    a['static_prediction']['aki_jra_v21'] = {'total': 10.0, 'axes': axes}
    if signed:
        a['final_receipt'] = {'receipt': {'timestamp': signed}}
    if gate_outer is not None:
        a['aki_information_gate'] = gate_outer
    if gate_pkg is not None:
        a['final_prediction_package']['aki_information_gate'] = gate_pkg
    if category is not None:
        a['final_prediction_package']['official_aki_package'] = {'components': {'external_change': {
            'contributions': [{'category': category, 'contribution': 100}]}}}
    return a


LIM = {'status': 'LIMITED', 'action': 'PAPER', 'reason': 'EXTERNAL_VARIATION_UNOBSERVABLE'}
NEW = {'status': 'LIMITED', 'action': 'PAPER', 'reason': 'NEWCOMER_ROLE_POLICY_UNVALIDATED / OBSERVED_CHANNELS_NOT_BET_CONFIDENCE'}


def test_v2_uses_package_contribution_category():
    assert '外部変動：比較観測不足' in render_ticket_tree(_aki_art(gate_pkg=LIM, category='UNOBSERVABLE'))['text']
    # 初出走の LIMITED でも観測がある（HIGH＝値 100）なら数値を表示する（Astra #753 追試 1）
    txt = render_ticket_tree(_aki_art(gate_pkg=NEW, category='HIGH'))['text']
    assert '外部変動 100.000' in txt and '比較観測不足' not in txt
    assert '外部変動 100.000' in render_ticket_tree(_aki_art(gate_pkg={'status': 'KNOWN'}, category='LOW'))['text']
    # パッケージの寄与が無ければゲートの理由で判定
    assert '外部変動：比較観測不足' in render_ticket_tree(_aki_art(gate_pkg=LIM))['text']
    assert '外部変動 100.000' in render_ticket_tree(_aki_art(gate_pkg=NEW))['text']


def test_v1_finals_keep_saved_rendering():
    # 境界より前に署名・署名時刻なしの FINAL は従来（外側のゲートだけ）と同じ表示＝保存済みの表示の再投影が一致
    for signed in ("2026-12-13T11:20:00+09:00", None):
        assert '外部変動 100.000' in render_ticket_tree(_aki_art(gate_pkg=LIM, signed=signed, category='UNOBSERVABLE'))['text']
        assert '外部変動：比較観測不足' in render_ticket_tree(_aki_art(gate_outer=LIM, signed=signed))['text']
    render_ticket_tree(_aki_art(gate_outer={'status': 'KNOWN'}, gate_pkg=LIM, signed="2026-12-13T11:20:00+09:00"))   # v1 は不一致検査もしない


def test_gate_mismatch_between_outer_and_package_is_rejected():
    import pytest
    with pytest.raises(TicketTreeError, match='AKI_INFORMATION_GATE_MISMATCH'):
        render_ticket_tree(_aki_art(gate_outer={'status': 'KNOWN'}, gate_pkg={'status': 'LIMITED'}))
