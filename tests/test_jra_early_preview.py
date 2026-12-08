import copy
import datetime as dt
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
for p in ("runtime", "runtime/jra_source_runtime", "runtime/analysis"):
    sys.path.insert(0, str(ROOT / p))
import jra_early_preview as EP  # noqa: E402
from jra_supplemental_evidence_pack import _sha as pack_sha  # noqa: E402

CARD = ('<h2><span class="main"><span class="cap"><span class="num">第27回</span></span>'
        '<span class="race_name">チャンピオンズカップ<span class="grade_icon lg">'
        '<img src="/JRADB/img/grade/icon_grade_{g}.png" alt="G" /></span></span></span></h2>'
        '<div class="past">みやこS <img src="/JRADB/img/grade/icon_grade_g3.png"></div>')
PLAIN = ('<h2><span class="main"><span class="race_name">りんくうステークス</span></span></h2>'
         '<div class="past">前走 <img src="/JRADB/img/grade/icon_grade_g1.png"></div>')


# ---------------------------------------------------------------- scope: graded flat races only

@pytest.mark.parametrize("g", ["g1", "g2", "g3"])
def test_graded_flat_race_is_in_scope(g):
    assert EP.grade_from_card_html(CARD.format(g=g)) == g


def test_ungraded_race_out_of_scope_even_if_a_past_run_shows_a_grade_icon():
    assert EP.grade_from_card_html(PLAIN) is None
    with pytest.raises(EP.EarlyPreviewError, match="GRADED_ONLY"):
        EP.require_graded(EP.grade_from_card_html(PLAIN))


@pytest.mark.parametrize("g", ["jg1", "jg2", "jg3"])
def test_jump_graded_race_out_of_scope(g):
    assert EP.grade_from_card_html(CARD.format(g=g)) is None


def test_discover_returns_only_graded_open_races_and_never_fetches_class_races():
    rows = [{"race_no": 1, "post_time": "10:00", "raw": "10時00分 2歳未勝利 芝1,600m16頭", "title": "2歳未勝利"},
            {"race_no": 10, "post_time": "15:01", "raw": "15時01分 志摩特別 3歳以上2勝クラス 芝1,600m12頭", "title": "志摩特別"},
            {"race_no": 11, "post_time": "15:40", "raw": "15時40分 チャンピオンズカップ 3歳以上オープン ダート1,800m16頭",
             "title": "チャンピオンズカップ"},
            {"race_no": 12, "post_time": "16:25", "raw": "16時25分 りんくうS 3歳以上オープン ダート1,200m16頭", "title": "りんくうS"}]
    fetched = []

    def card(d, k, n):
        fetched.append(n)
        return CARD.format(g="g1") if n == 11 else PLAIN
    out = EP.discover_graded("2026-12-06", meetings=lambda d: ["中京"], resolve=lambda d, v: ("0720260402", rows),
                             fetch_card=card)
    assert [(x["race_no"], x["grade"]) for x in out] == [(11, "g1")]
    assert sorted(fetched) == [11, 12]


def test_replay_refuses_a_non_graded_race(tmp_path, monkeypatch):
    rid = "KM-JRA-HSN-20261206-R11"   # りんくうステークス (OP, ungraded)
    if not (ROOT / f"runtime/executions/{rid}-LIVE-R1/SOURCE").exists():
        pytest.skip("Rev1 SOURCE not in checkout")
    with pytest.raises(EP.EarlyPreviewError, match="GRADED_ONLY"):
        EP.replay_race(rid, "frame")


def test_graded_rev1_races_of_a_past_day():
    if not (ROOT / "runtime/executions/KM-JRA-CHK-20261206-R11-LIVE-R1/SOURCE").exists():
        pytest.skip("Rev1 SOURCE not in checkout")
    got = EP.graded_rev1_races("2026-12-06")
    assert "KM-JRA-CHK-20261206-R11" in got and "KM-JRA-HSN-20261206-R11" not in got


# ---------------------------------------------------------------- missing facts are never filled

def _art():
    return {"race_id": "KM-JRA-CHK-20261206-R11", "prediction_cutoff": "2026-12-06T15:35:00+09:00",
            "jra_official_race_card_detail": {"source_snapshot_sha256": "S", "runners": [
                {"horse_no": 1, "win_odds": 3.2, "popularity_rank": 1, "current_body_weight": 480, "current_body_weight_change": 2},
                {"horse_no": 2, "win_odds": 8.0, "popularity_rank": 2, "current_body_weight": 500, "current_body_weight_change": -4}],
                "race_environment": {"going": "重", "weather": "曇", "going_surface": "ダ"},
                "race_context": {"going": "重", "weather": "曇"}},
            "jra_race_context": {"going": "重", "weather": "曇", "surface": "ダ"},
            "jra_official_runner_universe": {"runners": [{"runner_id": "1", "body_weight": 480, "body_weight_change": 2},
                                                         {"runner_id": "2", "body_weight": 500, "body_weight_change": -4}]},
            "jra_official_market_observation": {"runners": []}, "aki_external_observations": [{}, {}],
            "aki_external_observation_status": {"status": "PASS"},
            "jra_official_same_day_results": {"races": []}, "jma_weather_evidence": {"x": 1},
            "jra_current_environment_binding": {"x": 1}, "jra_official_horse_history": {"x": 1},
            "sources": [{"source_id": "JRA-OFFICIAL-RACE-CARD-DETAIL", "snapshot_sha256": "S", "raw_gzip_b64": "AAAA"},
                        {"source_id": "JRA-SAME-DAY-R01-RESULT"},
                        {"source_id": "JRA-OFFICIAL-RACE-CARD-DETAIL-REOBSERVATION"},
                        {"source_id": "JRA-OFFICIAL-HORSE-HISTORY"}]}


def test_strip_day_of_facts_leaves_missing_as_missing():
    a = _art()
    s = EP.strip_day_of_facts(a)
    for r in s["jra_official_race_card_detail"]["runners"]:
        assert all(r[k] is None for k in EP.DAY_OF_DETAIL_FIELDS)
    for r in s["jra_official_runner_universe"]["runners"]:
        assert r["body_weight"] is None and r["body_weight_change"] is None
    assert s["jra_race_context"]["going"] is None and s["jra_race_context"]["weather"] is None
    for k in ("jra_official_market_observation", "aki_external_observations", "jra_official_same_day_results",
              "jma_weather_evidence", "jra_current_environment_binding"):
        assert k not in s
    assert s["aki_external_observation_status"]["status"] == "MISSING"
    ids = [x["source_id"] for x in s["sources"]]
    assert "JRA-SAME-DAY-R01-RESULT" not in ids and "JRA-OFFICIAL-RACE-CARD-DETAIL-REOBSERVATION" not in ids
    assert "raw_gzip_b64" not in s["sources"][0]
    assert s["jra_official_horse_history"] == {"x": 1}           # pre-race facts stay
    assert a["jra_official_race_card_detail"]["runners"][0]["win_odds"] == 3.2   # input untouched


def test_information_ledger_names_every_missing_item():
    s = EP.strip_day_of_facts(_art())
    used, missing = EP.information_ledger(s, {"kept": [], "dropped": ["BLOODB-1"]}, "frame", "PAST_REPLAY")
    text = "／".join(missing)
    for word in ("単勝オッズ", "当日馬体重", "馬場状態", "AKI", "BB", "KB", "TSL"):
        assert word in text
    assert any("過去走" in x for x in used)


def test_live_eve_with_presale_odds_uses_them():
    a = _art()
    a["aki_external_observation_status"] = {"status": "MISSING"}
    used, missing = EP.information_ledger(a, {"kept": ["BLOODB-1", "KEIBABOOK-1"]}, "eve", "LIVE")
    assert "単勝オッズ・人気" in used and any(x.startswith("BB") for x in used) and any(x.startswith("KB") for x in used)
    assert any(x.startswith("TSL") for x in missing)


def _pack():
    p = {"profile": "KM-JRA-SUPPLEMENTAL-EVIDENCE-PACK-v1.0-20260926", "family_id": "JRA",
         "race_id": "KM-JRA-CHK-20261206-R11", "captured_at": "2026-12-06T05:41:33Z",
         "owner_decision": "OWNER-2026-11-14-BLOODB-PRIMARY-TSL-SECONDARY",
         "sources": [{"source_id": "KEIBABOOK-1", "available_at": "2026-12-05T12:30:00Z", "ingested_at": "2026-12-05T12:31:00Z"},
                     {"source_id": "BLOODB-1", "available_at": "2026-12-06T02:22:00Z", "ingested_at": "2026-12-06T02:23:00Z"}],
         "runner_features": {"1": {"workout": {"category": "GOOD", "evidence_refs": ["SUPP:KEIBABOOK-1"]},
                                   "sire_track_signal": {"category": "STRONG", "evidence_refs": ["SUPP:BLOODB-1"]}},
                             "2": {"sire_track_signal": {"category": "WEAK", "evidence_refs": ["SUPP:BLOODB-1"]}}}}
    p["pack_sha256"] = pack_sha(p)
    return p


def test_pack_keeps_only_sources_out_before_the_stage():
    at = EP.stage_time("2026-12-06", "eve")          # 12/5 21:43 JST = 12:43Z
    pack, rep = EP.filter_pack(_pack(), at, replay=True)
    assert rep["kept"] == ["KEIBABOOK-1"] and rep["dropped"] == ["BLOODB-1"] and rep["status"] == "PACK_PARTIAL"
    assert pack["runner_features"] == {"1": {"workout": {"category": "GOOD", "evidence_refs": ["SUPP:KEIBABOOK-1"]}}}
    assert pack["pack_sha256"] == pack_sha({k: v for k, v in pack.items() if k != "pack_sha256"})
    assert EP._t(pack["captured_at"]) <= at


def test_no_pack_source_at_stage_means_no_pack():
    pack, rep = EP.filter_pack(_pack(), EP.stage_time("2026-12-06", "frame"), replay=True)
    assert pack is None and rep["status"] == "NO_SOURCE_AVAILABLE_AT_STAGE"
    assert EP.filter_pack(None, EP.stage_time("2026-12-06", "frame"), replay=True)[1]["status"] == "NO_PACK"


def test_stage_times():
    assert EP.stage_time("2026-12-13", "frame").isoformat() == "2026-12-11T21:43:00+09:00"   # Sun race → Fri night
    assert EP.stage_time("2026-12-12", "frame").isoformat() == "2026-12-10T21:43:00+09:00"   # Sat race → Thu night
    assert EP.stage_time("2026-12-13", "eve").isoformat() == "2026-12-12T21:43:00+09:00"


# ---------------------------------------------------------------- never the Production record

@pytest.mark.parametrize("rel", ["runtime/final_artifacts/X.json", "runtime/executions/X/SOURCE/a.json",
                                 "runtime/jra_formal_intents/X.json", "runtime/jra_delivery_ledger/x.json",
                                 "runtime/results/X.json"])
def test_writes_outside_research_dir_are_refused(tmp_path, rel):
    with pytest.raises(EP.EarlyPreviewError, match="OUTSIDE_RESEARCH_DIR"):
        EP._write(tmp_path / rel, {"x": 1}, root=tmp_path)


def test_record_is_reference_only_and_unsigned(monkeypatch):
    monkeypatch.setattr(EP, "compute", lambda *a, **k: {
        "ranking": ["2", "1"], "active_columns": {"W": ["2"], "P2": ["1", "2"], "P3": ["1", "2"]},
        "tickets": [{"bet_type": "EXACTA", "selection": [2, 1], "stake": 100}], "investment": 100,
        "_static_prediction": {"ranking": ["2", "1"]}})
    s = EP.strip_day_of_facts(_art())
    race = {"race_id": "KM-JRA-CHK-20261206-R11", "race_name": "チャンピオンズカップ", "grade": "GⅠ",
            "scheduled_post_at": "2026-12-06T15:40:00+09:00"}
    rec = EP.build_record(race=race, stage="frame", mode="LIVE", intent={}, env={}, art=s,
                          pack_report={"kept": [], "dropped": []}, created_at="2026-12-04T12:43:00+00:00",
                          stage_at=EP.stage_time("2026-12-06", "frame"), frozen_at="x")
    assert rec["production_effect"] == "NONE" and rec["signed"] is False and rec["settled"] is False
    assert rec["counted_in_official_record"] is False and rec["record_only"] and rec["reference_only"]
    assert "signature" not in rec and "receipt" not in rec
    assert "参考のみ" in rec["ticket_tree"] and "EV" in rec["ticket_tree"]
    msg = EP.delivery_message(rec)
    assert msg.startswith("【参考・早期版】チャンピオンズカップ（GⅠ） 12/6（日）15:40")
    assert msg.rstrip().endswith(EP.FOOTER)
    assert "欠けた情報" in msg and "単勝オッズ" in msg


def test_card_not_out_yet_is_recorded_not_invented(tmp_path):
    def boom(d):
        raise ValueError("JRA_RESOLVER_MEETING_UNIVERSE_UNRESOLVED")
    out = EP.run_live("2026-12-12", "frame", root=tmp_path, discover=boom)
    assert out[0]["status"] == "CARD_NOT_AVAILABLE"
    files = sorted(p.relative_to(tmp_path).as_posix() for p in tmp_path.rglob("*") if p.is_file())
    assert files == ["runtime/jra_early_preview/2026-12-12/_status.frame.json"]


def test_compare_diff_with_rev1(tmp_path):
    rid = "KM-JRA-CHK-20261206-R11"
    (tmp_path / "runtime/final_artifacts").mkdir(parents=True)
    (tmp_path / f"runtime/final_artifacts/{rid}.json").write_text(json.dumps({
        "sha256": "F", "final_prediction_package": {"ranking": ["1", "2", "3"]},
        "role_registry": [{"runner_id": "1", "column": "W", "status": "CORE"}],
        "final_ticket": {"tickets": [{"bet_type": "EXACTA", "selection": [1, 2], "stake": 100}], "total_investment": 100}}))
    EP._write(EP.out_dir("2026-12-06", tmp_path) / f"{rid}.frame.json", {
        "race_id": rid, "stage": "frame", "stage_label": "枠順確定版", "status": "COMPUTED", "mode": "PAST_REPLAY",
        "static_ranking": ["2", "1", "3"], "W": ["1", "2"], "tickets": [{"bet_type": "EXACTA", "selection": [1, 2], "stake": 100},
                                                                       {"bet_type": "EXACTA", "selection": [2, 1], "stake": 100}],
        "race": {"race_name": "X", "grade": "GⅠ", "scheduled_post_at": "2026-12-06T15:40:00+09:00"},
        "information_used": [], "information_missing": []}, tmp_path)
    d = EP.compare_race(rid, "2026-12-06", tmp_path)["stages"]["frame"]
    assert d["ranking_equal"] is False and d["top1_equal"] is False
    assert d["W_added"] == ["2"] and d["W_removed"] == []
    assert (d["tickets_common"], d["tickets_only_early"], d["tickets_only_rev1"]) == (1, 1, 0)
    assert (tmp_path / f"runtime/jra_early_preview/2026-12-06/{rid}.diff.json").exists()


def test_real_rev1_source_strip_and_grade():
    from jra_rev2_recompute import source_envelope
    env = source_envelope("KM-JRA-CHK-20261206-R11", ROOT)
    if not env:
        pytest.skip("Rev1 SOURCE not in checkout")
    assert EP.grade_from_source(env["artifact"]) == "g1"
    s = EP.strip_day_of_facts(env["artifact"])
    assert all(r["win_odds"] is None and r["current_body_weight"] is None
               for r in s["jra_official_race_card_detail"]["runners"])
    assert s["jra_race_context"]["going"] is None
    from jra_observed_context import resolve_primary_observed_context
    assert resolve_primary_observed_context(s)["going"] is None


def test_aki_refusal_is_a_no_bet_like_production(monkeypatch):
    monkeypatch.setattr(EP, "compute", lambda *a, **k: {
        "ranking": ["3", "1", "2"], "active_columns": {"W": [], "P2": [], "P3": []}, "aki_action": "NO_BET",
        "aki_no_bet_reason": "AKI_SINGLE_HEAD_FORBIDDEN", "tickets": [], "investment": 0,
        "_static_prediction": {"ranking": ["3", "1", "2"]}})
    race = {"race_id": "KM-JRA-KYO-20261129-R12", "race_name": "京阪杯", "grade": "GⅢ",
            "scheduled_post_at": "2026-11-29T15:35:00+09:00"}
    rec = EP.build_record(race=race, stage="eve", mode="PAST_REPLAY", intent={}, env={},
                          art=EP.strip_day_of_facts(_art()), pack_report={"kept": []}, created_at="x",
                          stage_at=EP.stage_time("2026-11-29", "eve"), frozen_at="x")
    assert rec["status"] == "NO_BET" and rec["tickets"] == [] and rec["investment"] == 0
    assert "見送り" in rec["ticket_tree"]
    assert "見送り" in EP.delivery_message(rec) and "3-1-2" in EP.delivery_message(rec)


def test_aki_no_bet_set_is_productions():
    from jra_aki_no_bet_terminal import ADMISSIBLE
    assert "AKI_SINGLE_HEAD_FORBIDDEN" in ADMISSIBLE
