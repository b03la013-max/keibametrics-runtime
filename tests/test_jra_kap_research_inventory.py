import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_kap_research_inventory as I


def test_stage_and_decision_n():
    assert I.stage_of("W_PLUS_MARKET_TOP3") == "W（頭）"
    assert I.stage_of("DEBUT_SPRINT_EXTEND_P3") == "P3（3着）"
    assert I.stage_of("EXACTA_ONLY") == "券種・券面"
    assert I.stage_of("SKIP_HEAVY_GOING") == "見送り"
    assert I.decision_n({"promote_if": "発火30R以上で…", "reject_if": "発火60Rで…"}) == 30
    assert I.decision_n({"reject_if": "at 50 firing races not better than the control"}) == 50
    assert I.decision_n({"rule": "x"}) is None


def test_status_rules_do_not_adopt():
    base = {"arm": "X", "control": False, "first_eligible": "20261219", "tracker": "runtime/analysis/jra_role_candidate_replay.py",
            "frozen": 0, "fired": 0, "decision_n": 30}
    assert I.status(dict(base), "20261217")[0] == "開始前"
    assert I.status(dict(base, first_eligible="20261212"), "20261217")[0].startswith("未凍結")
    assert I.status(dict(base, first_eligible="20261205", frozen=60, fired=30), "20261217")[0] == "判断可能"
    assert I.status(dict(base, control=True), "20261217")[0] == "対照"
    # 採用は ledger で確定した腕だけ（ここで新たに採用しない）。W 幅 v1.0 は 12/26 に戻した
    assert set(I.ADOPTED) == set()
    assert set(I.ROLLED_BACK) == {"W_PLUS_STATIC2_SAME_BUDGET"}
    assert I.status(dict(base, arm="W_PLUS_STATIC2_SAME_BUDGET"), "20261231")[0] == "戻し（終了）"
    assert I.status(dict(base, file_status="DORMANT_BASE_ROLLED_BACK"), "20261231")[0].startswith("休止・終了")


def test_reject_rules_keep_registered_controls():
    assert I.REJECT_AT_100["P2_KRS_HEAD_LOCAL"][1] == "P2_STATIC_NEXT_CONTROL"
    assert I.REJECT_AT_100["W_PLUS_MARKET_TOP3"][1] == "W_PLUS_STATIC_SAME_COUNT_CONTROL"
    assert I.REJECT_AT_100["EXACTA_ONLY"][1] == "DROP_TRIFECTA"
