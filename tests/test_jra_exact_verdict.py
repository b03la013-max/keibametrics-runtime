"""Drive reading 2026-12-21 (HQ3_JRA_CP016/CP017, GitHub #811/#766): integer re-check recorded beside
the published verdicts.  Synthetic rank lists only; the published verdict is never changed."""
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO / "runtime"))
sys.path.insert(0, str(REPO / "runtime/analysis"))

import jra_exact_verdict as X  # noqa: E402
import jra_zaiw_rebase_v12 as z  # noqa: E402
import jra_auto_adoption_monitor as M  # noqa: E402

TOP = list("123")
XR, YR, UR = "12345678", "12435678", "12453678"


def _item(a, b, s="X"):
    return dict(surface=s, champion_v1_2=z._metrics(list(a), TOP), challenger=z._metrics(list(b), TOP))


def _case(k):
    return [_item(a, b) for a, b in [(YR, UR if i < k else XR) for i in range(100)]]


def test_rank_units_exact_and_rejects_non_thirds():
    assert X.rank_units([1 / 3, -2 / 3, 0.0, 4 / 3 - 1]) == [1, -2, 0, 1]
    assert X.rank_units([0.1]) is None


def test_same_draws_as_float_bootstrap():
    import random
    d = [(i % 7 - 3) / 3 for i in range(60)]
    rnd = random.Random(1115)
    bs = sorted(sum(rnd.choice(d) for _ in d) / len(d) for _ in range(2000))
    r = X.rank_interval(d, 1115)
    assert abs(r["ci95"][0] - bs[50]) < 1e-9 and abs(r["ci95"][1] - bs[1949]) < 1e-9


def test_811_upper_end_zero_is_not_promotion():
    out = z.judge(_case(41))
    ex = out["exact_check"]
    assert ex["bound_sums"][1] == 0 or ex["upper_lt_0"] is False
    assert ex["verdict"] == "CONTINUE"
    # published float verdict is left as computed (-2.2e-16 < 0 -> PROMOTION); the exact check disagrees
    assert out["verdict"] == "PROMOTION_ELIGIBLE_VS_V1_2" and ex["agrees"] is False


def test_811_neighbours_agree():
    for k in (39, 42):
        out = z.judge(_case(k))
        assert out["exact_check"]["agrees"] is True


def test_winner_minus_2pt_and_surface_0_3_are_inclusive_as_registered():
    rows = [_item("18765432" if i < 50 else "87615432", XR if i < 48 else "23415678") for i in range(100)]
    assert z.judge(rows)["exact_check"]["conditions"]["winner_in_top3_not_worse_2pt"] is True
    rows = [_item(XR, YR, "Y")] * 27 + [_item(XR, XR, "Y")] * 3 + [_item("18765432", XR)] * 70
    assert z.judge(rows)["exact_check"]["conditions"]["no_surface_ge30_worse_0_3"] is True


def test_monitor_lower_end_zero_is_keep_and_published_unchanged():
    def rows(k):
        out = []
        for i in range(100):
            new = [1, 2, 4, 3, 5]
            old = [1, 2, 4, 5, 3] if i < k else [1, 2, 3, 4, 5]
            rn = {h: new.index(h) + 1 for h in new}
            ro = {h: old.index(h) + 1 for h in old}
            out.append(dict(race_id=str(i), new_top3_mean_rank=sum(rn[t] for t in (1, 2, 3)) / 3,
                            previous_top3_mean_rank=sum(ro[t] for t in (1, 2, 3)) / 3,
                            new_winner_in_top3=True, previous_winner_in_top3=True))
        return out
    for k in (40, 41, 42):
        v = M.verdict({"adoption_id": "SYN"}, rows(k))
        ex = v["exact_check"]
        assert ex["verdict"] == ("ROLLBACK_DUE" if ex["bound_sums"][0] > 0 else "KEEP")
        assert v["verdict"] in ("KEEP", "ROLLBACK_DUE")


def test_w_width_10pt_equal_is_rollback_inclusive():
    # adopted: excl-max PFS 20.00%, shadow 30.00% over 30 races of 1,000 yen -> exactly 10 points lower
    rows = [dict(adopted_investment=1000, shadow_investment=1000, adopted_payout=0, shadow_payout=0)
            for _ in range(30)]
    rows[0]["adopted_payout"], rows[1]["adopted_payout"] = 50000, 6000
    rows[0]["shadow_payout"], rows[1]["shadow_payout"] = 50000, 9000
    assert X.w_pfs_due(rows) is True
    rows[1]["adopted_payout"] = 6010
    assert X.w_pfs_due(rows) is False
    v = M.w_width_verdict({"adoption_id": "SYN"}, rows)
    assert v["exact_check"]["published_verdict"] == v["verdict"]


def test_w_width_under_30_is_monitoring():
    rows = [dict(adopted_investment=1000, shadow_investment=1000, adopted_payout=0, shadow_payout=0)] * 25
    assert X.w_width_check(rows, "MONITORING")["verdict"] == "MONITORING"


def test_research_forward_hint_only():
    r = X.research_forward_check([1 / 3] * 30, "OOS_EVALUATING")
    assert r["verdict"] == "REJECTED" and r["published_status"] == "OOS_EVALUATING"
