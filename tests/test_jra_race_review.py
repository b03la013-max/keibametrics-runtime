import copy, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "runtime"), str(ROOT / "runtime/jra_source_runtime"), str(ROOT / "runtime/analysis")]
import jra_race_review as R


def test_condition_key_parts():
    assert R.class_of("ジャパンカップ 3歳以上オープン（国際）") == "G1"
    assert R.class_of("3歳以上2勝クラス") == "2勝" and R.class_of("障害3歳以上未勝利") == "障害"
    assert R.dist_band(1400) == "短距離(〜1400)" and R.dist_band(2400) == "長距離(2300〜)"
    assert R.surface_of("芝→ダート") == "障害" and R.surface_of("ダ") == "ダ"
    assert R.condition_key("東京", "芝", 2400, "G1", "良") == "東京・芝・2400・G1・良"


def _rec(w, s, t, wc=1, hit=False, pfs=0.0):
    return {"state_class": "PREDICTED", "w_count": wc, "winner": w, "second": s, "third": t,
            "hit": hit, "pfs": pfs, "info_gaps": []}


def test_weakness_types_are_fixed_rules():
    miss = _rec({"static_rank": 2, "class": "TOP3_OUT", "in_role": False}, {"static_rank": 9, "in_role": False},
                {"in_role": False})
    assert R.weakness_types(miss) == ["W_ROLE_MISS_SINGLE", "SECOND_RANK7P"]
    p2 = _rec({"static_rank": 1, "class": "TOP3_IN", "in_role": True}, {"static_rank": 5, "in_role": False},
              {"in_role": True})
    assert R.weakness_types(p2) == ["P2_MISS_WITH_W_HIT"]
    hl = _rec({"static_rank": 1, "class": "TOP3_IN", "in_role": True}, {"static_rank": 2, "in_role": True},
              {"in_role": True}, hit=True, pfs=52.1)
    assert R.weakness_types(hl) == ["HIT_BUT_LOSS"]


def test_backfill_never_replaces_same_day_row():
    led = {"rows": [{"race_id": "A", "date": "2026-11-29", "backfill": False, "x": 1}]}
    R.upsert(led, [{"race_id": "A", "date": "2026-11-29", "backfill": True, "x": 2},
                   {"race_id": "B", "date": "2026-11-28", "backfill": True, "x": 3}])
    by = {r["race_id"]: r for r in led["rows"]}
    assert by["A"]["x"] == 1 and by["B"]["x"] == 3


def test_public_record_drops_private_bands():
    assert "_private_bands" not in R.public({"race_id": "A", "_private_bands": {"1": {"x": "STRONG"}}})


def test_venue_summary_eligibility():
    rows = [{"venue": "京都", "date": "2026-11-29", "state_class": "PREDICTED", "band_key": "k",
             "weakness_types": ["P2_MISS_WITH_W_HIT"], "investment": 100, "payout": 0} for _ in range(3)]
    vs = R.venue_summary({"rows": rows}, "2026-11-29")
    assert vs["京都"]["eligible_types"] == ["P2_MISS_WITH_W_HIT"] and vs["京都"]["today"]["P2_MISS_WITH_W_HIT"] == 3


def test_kyo_venue_arm_fires_only_at_kyoto_single_head():
    import jra_role_candidate_replay as J
    f = {"race_id": "KM-JRA-KYO-20270104-R01", "venue_id": "KYO",
         "role_registry": [{"column": "W", "runner_id": "3", "status": "CORE"}],
         "static_prediction": {"ranking": ["3", "1", "2", "4"]},
         "final_ticket": {"tickets": [{"bet_type": "TRIO", "selection": [1, 2, 3], "stake": 100}]}}
    g = copy.deepcopy(f)
    assert J.kyo_w1_exacta_field(g)
    tk, inv = J._filtered_tickets(g)
    assert [t["selection"] for t in tk] == [[3, 1], [3, 2], [3, 4]] and inv == 300
    t = copy.deepcopy(f); t["venue_id"] = "TKY"; t["race_id"] = "KM-JRA-TKY-20270104-R01"
    assert not J.kyo_w1_exacta_field(t)
    w2 = copy.deepcopy(f); w2["role_registry"].append({"column": "W", "runner_id": "1", "status": "CORE"})
    assert not J.kyo_w1_exacta_field(w2)


def test_refresh_keeps_session_notes_and_waits_for_results(tmp_path, monkeypatch):
    import json
    od = tmp_path / '2026-12-06'
    od.mkdir()
    rid = 'KM-JRA-TKY-20261206-R01'
    (od / f'{rid}.json').write_text(json.dumps({'race_id': rid, 'history_available': False,
                                                 'session_note': {'lines': ['x']}}), encoding='utf-8')
    monkeypatch.setattr(R, 'OUT', tmp_path)
    monkeypatch.setattr(R, 'LEDGER', tmp_path / 'ledger.json')
    monkeypatch.setattr(R, 'history_races', lambda d: {})
    assert R.refresh('2026-12-06')['reason'] == 'NO_RESULTS_YET'
    monkeypatch.setattr(R, 'history_races', lambda d: {rid: {'runners': []}})
    monkeypatch.setattr(R, 'venue_summary', lambda l, d: {})
    monkeypatch.setattr(R, 'run_day', lambda d, write=False: ([{'race_id': rid, 'history_available': True,
        'session_note': None, 'condition_key': 'k', 'state_class': 'PREDICTED', 'first_failure': None,
        'pfs': 0, 'weakness_types': [], 'p1': []}], {}))
    out = R.refresh('2026-12-06')
    assert out['refreshed'] == 1
    rec = json.loads((od / f'{rid}.json').read_text(encoding='utf-8'))
    assert rec['session_note'] == {'lines': ['x']} and rec['refreshed_after_results'] is True
    assert R.refresh('2026-12-06')['reason'] == 'ALREADY_COMPLETE'


def test_chukyo_and_kokura_race_id_codes_map_to_venue_names():
    # race_ids use CHK (中京) and KKR (小倉); the venue summary must not leak raw codes.
    assert R.VENUE_JA['CHK'] == '中京'
    assert R.VENUE_JA['KKR'] == '小倉'


def test_going_provenance_stale_friday_announcement_is_not_condition():
    # Drive 精読 2026-12-06 司令部13 P0: 阪神・中京 reviews showed the 12/4-noon going as the race going.
    obs = {"turf": "良", "dirt": "重", "condition_at": "12月4日（金曜）正午"}
    g, pv = R.going_provenance(None, obs, "芝", "2026-12-06")
    assert g is None and pv["going_source"] == "DAILY_OBSERVATION_STALE" and pv["going_observed_stale"] == "良"
    assert R.condition_key("阪神", "芝", 1800, "3勝", g).endswith("馬場不明")
    assert "馬場不明" in R.going_note({**pv, "going": g})


def test_going_provenance_race_day_and_official_result():
    obs = {"turf": "稍重", "dirt": "重", "condition_at": "12月6日（日曜）9時30分"}
    g, pv = R.going_provenance(None, obs, "ダ", "2026-12-06")
    assert g == "重" and pv["going_source"] == "DAILY_OBSERVATION_RACE_DAY" and pv["going_provisional"]
    g, pv = R.going_provenance("稍重", obs, "芝", "2026-12-06")
    assert g == "稍重" and pv == {"going_source": "OFFICIAL_RESULT", "going_provisional": False}
    g, pv = R.going_provenance(None, {}, "障害", "2026-12-06")
    assert g is None and pv["going_source"] == "NONE"
    assert not R.condition_at_is_race_day(None, "2026-12-06")


def test_dead_heat_places():
    run = lambda *fs: {"runners": [{"horse_no": i + 1, "finish": f} for i, f in enumerate(fs)]}
    assert R.tied_slots({}, run(1, 2, 3, 4)) == {}
    assert R.tied_slots({}, run(1, 2, 3, 3, 5)) == {3: ["3", "4"]}
    assert R.tied_slots({}, run(1, 2, 2, 4)) == {2: ["2", "3"], 3: ["2", "3"]}
    assert R.tied_slots({}, run(1, 1, 3, None)) == {1: ["1", "2"], 2: ["1", "2"]}
    assert R.tied_slots({}, run(1, 2, 2, 2)) == {2: ["2", "3", "4"], 3: ["2", "3", "4"]}
    pay = lambda t: {"official_result": {"payouts": {"TRIFECTA": t}}}
    assert R.tied_slots(pay([{"selection": [7, 8, 2]}, {"selection": [7, 8, 5]}]), None) == {3: ["2", "5"]}
    assert R.tied_slots(pay([{"selection": [12, 4, 13]}, {"selection": [12, 13, 4]}]), {}) == {2: ["4", "13"], 3: ["4", "13"]}
    assert R.tied_slots(pay({"selection": [1, 2, 3]}), None) == {} and R.tied_slots(None, None) == {}


def _tied_final(monkeypatch, roles):
    final = {"static_prediction": {"ranking": [1, 2, 3, 4]}, "final_ticket": {"tickets": []}}
    monkeypatch.setattr(R, "jload", lambda p, d=None: final if "final_artifacts" in str(p) else d)
    monkeypatch.setattr(R, "live", lambda f, c: [str(h) for h in roles[c]])
    monkeypatch.setattr(R, "pack_sources", lambda rid, f=None: ({"BLOODB-": 1, "KEIBABOOK-": 1, "TSL-": 1}, {}))


def _labels(listed, finishes):
    """build() with the history listing the tied runners in the given order."""
    h = {"runners": [{"horse_no": n, "finish": finishes[n], "popularity": n} for n in listed]}
    rec = R.build("KM-JRA-TKY-20261122-R12", "2026-11-22", {}, {"KM-JRA-TKY-20261122-R12": h}, {}, {})
    return rec, (rec["weakness_types"], rec["p1"], rec["p2"])


def test_dead_heat_labels_do_not_depend_on_the_listed_order(monkeypatch):
    win, orders = {1: 1, 2: 1, 3: 3, 4: 4}, ((1, 2, 3, 4), (2, 1, 3, 4))
    cases = [({"W": [2], "P2": [1], "P3": [3]}, None),                      # one of the tied winners is in W
             ({"W": [2], "P2": [4], "P3": [3]}, "P2_MISS_WITH_W_HIT"),      # and no tied runner is in P2
             ({"W": [4], "P2": [1], "P3": [3]}, "W_ROLE_MISS_SINGLE")]      # W misses both winners
    for roles, label in cases:
        _tied_final(monkeypatch, roles)
        (a, la), (b, lb) = (_labels(o, win) for o in orders)
        assert la == lb and la[0] == ([label] if label else [])
        assert any("W 外" in x for x in la[1]) == (label == "W_ROLE_MISS_SINGLE")
        assert [a["winner"]["horse_no"], b["winner"]["horse_no"]] == ["1", "2"]  # the listed runner is kept
    _tied_final(monkeypatch, {"W": [4], "P2": [1], "P3": [2, 3]})
    third = {4: 1, 1: 2, 3: 3, 2: 3}
    assert _labels((4, 1, 3, 2), third)[1] == _labels((4, 1, 2, 3), third)[1]


def test_no_dead_heat_keeps_the_listed_runner():
    p = {"horse_no": "7", "static_rank": 5, "in_role": False}
    assert R.representative(p) is p


def test_size_null_uniform_expectation_and_missing_rows():
    rows = [{"venue": "東京", "date": "2026-12-27", "state_class": "PREDICTED", "band_key": "k", "weakness_types": [],
             "investment": 0, "payout": 0, "field_size": n, "winner": {"class": c}}
            for n, c in ((12, "TOP3_IN"), (6, "RANK4_6"), (None, "TOP3_OUT"), ("x", "TOP3_IN"), (16, "TOP3_OUT"))]
    sn = R.venue_summary({"rows": rows}, "2026-12-27")["東京"]["size_null"]
    assert sn["races_with_field_size"] == 3 and sn["races_without_field_size"] == 2
    assert sn["winner_static_top3_observed"] == 2
    assert sn["winner_static_top3_uniform_expected"] == round(3 / 12 + 3 / 6 + 3 / 16, 2)
    assert sn["field_size_counts"] == {"6": 1, "12": 1, "16": 1}


def test_size_null_empty_and_ledger_row_keeps_field_size():
    assert R.size_null([])["winner_static_top3_uniform_expected"] is None
    rec = {"race_id": "A", "date": "2026-12-27", "venue": "中山", "condition_key": "c", "band_key": "b",
           "state_class": "PREDICTED", "w_count": 3, "field_size": 14,
           "winner": {}, "second": {}, "third": {}, "weakness_types": [], "investment": 0, "payout": 0, "pfs": None}
    assert R.ledger_row(rec)["field_size"] == 14
