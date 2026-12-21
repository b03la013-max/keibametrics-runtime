"""Drive 精読 n407 (#808) and n408 (#809): evidence/guard only, the existing thresholds are unchanged."""
from runtime.local_autopilot import auto_promote as ap
from runtime.local_autopilot import venue_improve as vi
from runtime.local_autopilot.formal_eval import krs_eval, krs_eval_tie_aware


def _venue_rows(paired):
    rows = []
    for i in range(60):
        r = dict(key=f"MIZ_{i % 12 + 1:02}", day=f"2026-12-{1 + i // 12:02}",
                 A=(6000, 4000, True, 60), B=(6000, 3000, True, 60))
        if i < paired:
            r["B6xA"] = (3000, 2000 if i < 2 else 100, True, 30)
            r["B6xB"] = (3000, 1000, True, 30)
        rows.append(r)
    return rows


def test_venue_partial_b6_sample_does_not_pass():
    out = vi.compare(_venue_rows(2), "A", "B", budget="B6_ALL30")
    assert out["checks"]["delivered_budget_rows"] is False and not out["passes"]
    assert out["delivered_budget"]["races"] == 2


def test_venue_full_b6_sample_judged_as_before():
    full = vi.compare(_venue_rows(60), "A", "B", budget="B6_ALL30")
    assert full["checks"]["delivered_budget_rows"] is True
    assert full["checks"]["delivered_budget_pfs"] is False and not full["passes"]   # 5.44% vs 33.33%


def test_venue_no_budget_series_unchanged():
    out = vi.compare(_venue_rows(2), "A", "B", budget=None)
    assert "delivered_budget_rows" not in out["checks"]


def _global_rows(paired, win_cut=True):
    rows = []
    venues = ["MIZ", "SAG", "KOC", "URW", "KAW"]
    for i in range(100):
        r = dict(key=f"{venues[i % 5]}_{i % 12 + 1:02}", day=f"2026-12-{1 + i // 10:02}",
                 C=(6000, 5000 if i % 3 else 7000, True, 60), H=(6000, 3000, i % 2 == 0, 60))
        if i < paired:
            r["B6xC"] = (3000, 3000 if win_cut else 100, True, 30)
            r["B6xH"] = (3000, 1000, True, 30)
        rows.append(r)
    return rows


def test_global_partial_b6_sample_held():
    out = ap.compare(_global_rows(2), "C", "H", budget="B6_ALL30")
    assert out["checks"]["delivered_budget_rows"] is False and not out["passes"]


def test_global_complete_sample_can_pass():
    out = ap.compare(_global_rows(100), "C", "H", budget="B6_ALL30")
    assert out["checks"]["delivered_budget_rows"] is True
    assert out["delivered_budget"]["races"] == 100


def _util(w, t3):
    return {"summary": [{"horse_no": n, "ranks": {"SSR-W": w.index(n) + 1, "SSR-T3": t3.index(n) + 1}} for n in w]}


def test_dead_heat_third_flips_listed_verdict_but_tie_aware_is_neutral():
    a, b = [1, 2, 3, 4, 5, 6], [1, 2, 4, 3, 5, 6]
    pay = {"WIN": {"1": 300}, "EXACTA": {"1-2": 900}, "TRIFECTA": {"1-2-3": 5000, "1-2-4": 6000}}
    v = [krs_eval({"ranking": a}, _util(a, b), {"order": o, "payouts": pay}) for o in (a, b)]
    assert [x["verdict"] for x in v] == ["WORSENED", "IMPROVED"]          # existing label, kept as is
    assert [x["tie_aware"]["verdict"] for x in v] == ["NEUTRAL", "NEUTRAL"]
    assert v[0]["tie_aware"]["top3_capture_static"] == 2.5 == v[0]["tie_aware"]["top3_capture_krs_ssr_t3"]


def test_no_dead_heat_no_tie_aware_field():
    a = [1, 2, 3, 4, 5, 6]
    pay = {"WIN": {"1": 300}, "EXACTA": {"1-2": 900}, "TRIFECTA": {"1-2-3": 5000}}
    out = krs_eval({"ranking": a}, _util(a, a), {"order": a, "payouts": pay})
    assert "tie_aware" not in out and out["verdict"] == "NEUTRAL"


def test_dead_heat_first_place_averages_winner_rank():
    static, w, t3 = [1, 2, 3, 4], [2, 1, 3, 4], [1, 2, 3, 4]
    pay = {"WIN": {"1": 200, "2": 250}, "EXACTA": {"1-2": 500, "2-1": 500}, "TRIFECTA": {"1-2-3": 900, "2-1-3": 900}}
    t = krs_eval_tie_aware(static, w, t3, [1, 2, 3, 4], pay)
    assert t["orders"] == 2 and t["winner_rank_diff"] == 0.0 and t["verdict"] == "NEUTRAL"


def test_missing_or_text_payouts_give_none():
    assert krs_eval_tie_aware([1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3], None) is None
    assert krs_eval_tie_aware([1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3], "{'WIN': {}}") is None
