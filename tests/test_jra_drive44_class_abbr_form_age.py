"""DRIVE44 recorded challengers (Drive 精読 J2 n368・n375, 2026-12-23). NON-PRODUCTION, record only."""
import copy, datetime as dt, glob, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis")); sys.path.insert(0, str(ROOT / "runtime"))
import jra_feature_challenger as FC
import jra_role_candidate_replay as rc

PROFILE = ROOT / "profiles/KM_JRA_FORWARD_OOS_PREREG_20261226_DRIVE44.json"


def test_profile_registered_record_only():
    p = json.loads(PROFILE.read_text())
    assert p["production_effect"] == "NONE" and p["record_only"] is True
    assert p["first_eligible_card"] == "2026-12-26"
    assert {a["id"] for a in p["arms"]} == {"CH_CLASSABBR", "CH_CLASSABBR_NEUTRAL_CONTROL", "FORM_FRESH_P3", "FORM_FRESH_MARKET_CONTROL"}
    assert all(a["promote_if"] and a["reject_if"] for a in p["arms"])
    assert all(k in rc.CANDIDATES for k in ("FORM_FRESH_P3", "FORM_FRESH_MARKET_CONTROL"))


def test_ch_all_keeps_registered_groups():
    assert set(FC.GROUPS) == {"KB4", "EXPERT", "PADDOCK", "EQUIP"}
    assert FC.ARMS[-2:] == ["CH_CLASSABBR", "CH_CLASSABBR_NEUTRAL_CONTROL"]


def test_class_strength_abbr():
    f = FC.class_strength_abbr
    assert f("新発田城特別 1勝ク") == 70.0 and f("麒麟山特別 2勝ク") == 74.0 and f("牝3勝ク") == 78.0
    assert f("ポートアイランドS OP") == 82.0 and f("メイS L") == 84.0
    assert f("京都新聞杯 GⅡ") == 92.0               # production reader first
    assert f("アンタレスS") is None and f("C1") is None and f("C2一") is None and f("") is None
    assert f("中日新聞杯") is None                    # stakes name without printed grade: never a lower grade


def _req(cp=None):
    runs_h = [{"date": "2026-11-01", "venue": "東京", "distance_m": 1600, "finish": 2, "field_size": 12, "race_name": "麒麟山特別"},
              {"date": "2026-10-01", "venue": "中山", "distance_m": 1600, "finish": 6, "field_size": 11, "race_name": "3歳上2勝クラス"},
              {"date": "2026-09-01", "venue": "新潟", "distance_m": 1400, "finish": 1, "field_size": 16, "race_name": "古町S"}]
    card = [{"date": "2026-11-01", "venue": "東京", "distance_m": 1600, "finish": 2, "field_size": 12, "race_class_text": "麒麟山特別 2勝ク"},
            {"date": "2026-09-01", "venue": "新潟", "distance_m": 1400, "finish": 1, "field_size": 16, "race_class_text": "古町S"}]
    ev = {} if cp is None else {"class_performance": cp}
    return {"race_id": "KM-JRA-NKY-20261226-R05", "race_date": "2026-12-26",
            "runners": [{"runner_id": 3, "evidence_features": ev}],
            "source_snapshot": {"jra_official_horse_history": {"runners": {"3": {"runs": runs_h}}},
                                "jra_official_race_card_detail": {"runners": [{"horse_no": 3, "recent_runs": card}]}}}


def test_class_abbr_fills_only_absent_and_control_same_runners():
    out = FC.class_abbr_features(_req())
    spec = out["3"]["class_performance"]
    # (0.55*74 + 45*10/11) and (0.55*74 + 45*5/10) -> mean
    v = ((0.55 * 74 + 45 * 10 / 11) + (0.55 * 74 + 45 * 0.5)) / 2
    assert spec["category"] == FC.percentile_band(v / 100) and f"{v:.6f}" in spec["source_fact"]
    assert spec["result_derived"] is False
    ctl = FC.class_abbr_neutral_control(out)
    assert list(ctl) == ["3"] and ctl["3"]["class_performance"]["category"] == "NEUTRAL"
    assert FC.class_abbr_features(_req({"category": "STRONG"})) == {}       # observed Production is never replaced


def test_class_abbr_needs_two_runs_and_a_card_read():
    r = _req()
    r["source_snapshot"]["jra_official_race_card_detail"]["runners"][0]["recent_runs"][0]["race_class_text"] = "麒麟山特別"
    assert FC.class_abbr_features(r) == {}    # only 1 readable run left


def test_classabbr_arms_on_real_request():
    for p in sorted(glob.glob(str(ROOT / "runtime/requests/KM-JRA-*-2026*-LIVE-R1-FORMAL.json"))):
        req = json.loads(Path(p).read_text())
        cab = FC.class_abbr_features(req)
        if not cab:
            continue
        a4 = FC.A4()
        out = FC.race_arms(req["race_id"], FC._mapping(), {g: {} for g in FC.GROUPS}, a4)
        assert not a4.errors
        assert out["filled_features"]["CH_CLASSABBR"] == out["filled_features"]["CH_CLASSABBR_NEUTRAL_CONTROL"] == len(cab)
        assert out["filled_features"]["CH_ALL"] == out["filled_features"]["CH_EQUIP"]   # CLASSABBR is not in CH_ALL
        assert out["rankings"]["PROD"] == [str(x) for x in req["static_prediction"]["ranking"]]
        return
    raise AssertionError("no December request with a CLASSABBR fill")


def _run(days_ago, finish, n=10, today=dt.date(2026, 12, 26)):
    return {"date": str(today - dt.timedelta(days=days_ago)), "finish": finish, "field_size": n}


def test_form_age_shift_direction():
    day = dt.date(2026, 12, 26)
    fresh = {"recent_runs": [_run(20, 1), _run(400, 10), _run(500, 10)]}
    stale = {"recent_runs": [_run(20, 10), _run(400, 1), _run(500, 1)]}
    assert rc.form_age_shift_jra(fresh, day) > rc.FORM_AGE_BAND
    assert rc.form_age_shift_jra(stale, day) < -rc.FORM_AGE_BAND
    assert rc.form_age_shift_jra({"recent_runs": [_run(20, 1)]}, day) is None
    assert rc.form_age_shift_jra({"recent_runs": [_run(0, 1), _run(30, 2)]}, day) is None   # same-day row ignored
    assert rc.form_age_shift_jra(fresh, None) is None


def _final():
    reg = []
    for col, live in (("W", [1]), ("P2", [2, 3]), ("P3", [4, 5])):
        for r in range(1, 11):
            reg.append({"column": col, "runner_id": r, "status": "CORE" if r in live else "EXCLUDED"})
    return {"race_id": "KM-JRA-NKY-20261226-R01", "static_prediction": {"ranking": list(range(1, 11))},
            "role_registry": reg, "pair_dispositions": [{"head": 1, "second": 2, "status": "CORE"}], "third_dispositions": []}


def _p3(g):
    return sorted(x["runner_id"] for x in g["role_registry"] if x["column"] == "P3" and x["status"] in rc.LIVE)


def test_form_fresh_candidate_and_control_same_count(monkeypatch):
    flat = [_run(20, 5), _run(60, 5)]
    runners = {str(i): {"horse_no": i, "recent_runs": list(flat)} for i in range(1, 11)}
    runners["8"]["recent_runs"] = [_run(20, 1), _run(400, 10)]
    runners["6"]["recent_runs"] = [_run(15, 1), _run(500, 9)]
    runners["4"]["recent_runs"] = [_run(15, 1), _run(500, 9)]     # already P3: ignored
    monkeypatch.setattr(rc, "race_card", lambda f, root=rc.ROOT: ({}, runners))
    monkeypatch.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: [10, 9, 8, 7, 6, 1, 2, 3, 4, 5])
    a, b = _final(), _final()
    assert rc.CANDIDATES["FORM_FRESH_P3"](a) and rc.CANDIDATES["FORM_FRESH_MARKET_CONTROL"](b)
    assert _p3(a) == [4, 5, 6, 8] and _p3(b) == [4, 5, 9, 10]


def test_form_fresh_no_fire_without_market():
    import pytest
    mp = pytest.MonkeyPatch()
    mp.setattr(rc, "race_card", lambda f, root=rc.ROOT: ({}, {"7": {"recent_runs": [_run(20, 1), _run(400, 10)]}}))
    mp.setattr(rc, "market_ranking", lambda f, root=rc.ROOT: None)
    try:
        assert not rc.CANDIDATES["FORM_FRESH_P3"](_final()) and not rc.CANDIDATES["FORM_FRESH_MARKET_CONTROL"](_final())
    finally:
        mp.undo()


def test_real_finals_pair_fires_on_same_races():
    for p in sorted(glob.glob(str(ROOT / "runtime/final_artifacts/KM-JRA-*-2026120*-R*.json")))[:20]:
        f = json.loads(Path(p).read_text())
        assert bool(rc.CANDIDATES["FORM_FRESH_P3"](copy.deepcopy(f))) == bool(rc.CANDIDATES["FORM_FRESH_MARKET_CONTROL"](copy.deepcopy(f))), p
