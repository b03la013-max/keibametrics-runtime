import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime" / "analysis"))
import jra_bvi_lab3_damline as lab3  # noqa: E402


def _run(date, venue, surface, finish, field=10, name="3歳未勝利"):
    return {"date": date, "venue": venue, "surface": surface, "finish": finish,
            "field_size": field, "distance_m": 1800, "race_name": name}


def _corpus(tmp_path, horses):
    p = tmp_path / "c"
    p.mkdir()
    (p / "x.json").write_text(json.dumps({"horses": horses}, ensure_ascii=False), encoding="utf-8")
    return str(p)


def test_first_dirt_and_unknown(tmp_path):
    horses = [
        {"horse_name": "A", "sire": "S", "dam": "D", "damsire": "DS",
         "runs": [_run("2025-01-01", "中山", "芝", 3), _run("2025-02-01", "中山", "ダ", 1),
                  _run("2025-03-01", "中山", "ダ", 5)]},
        {"horse_name": "B", "sire": "S", "dam": "D2", "damsire": "DS",
         "runs": [_run("2025-01-01", "大井", "ダ", 2), _run("2025-02-01", "中山", "ダ", 1)]},
    ]
    h = lab3.load_corpus(_corpus(tmp_path, horses))
    t, unk = lab3.first_dirt_targets(h)
    assert unk == 1
    assert len(t) == 1 and t[0]["date"] == "2025-02-01" and len(t[0]["prev"]) == 1


def test_sibling_point_in_time_excludes_same_day_and_self(tmp_path):
    horses = [
        {"horse_name": "A", "sire": "S", "dam": "D", "damsire": "DS",
         "runs": [_run("2025-02-01", "中山", "ダ", 10)]},
        {"horse_name": "Bro", "sire": "S2", "dam": "D", "damsire": "DS",
         "runs": [_run("2025-01-01", "中山", "ダ", 1), _run("2025-02-01", "中山", "ダ", 1),
                  _run("2025-03-01", "中山", "ダ", 1)]},
    ]
    h = lab3.load_corpus(_corpus(tmp_path, horses))
    idx = lab3.build_indexes(h)
    t = [x for x in lab3.first_dirt_targets(h)[0] if x["key"][0] == "A"][0]
    f = lab3.features(t, h, idx, 0.5, 0.5)
    assert f["sib_d_n"] == 1          # only the 2025-01-01 run (before), not same day / after
    assert abs(f["sib_d"] - (0.0 + 5 * 0.5) / 6) < 1e-9
    # own result never enters the dam index for itself
    s, n = idx[2].stat("D", "2026-01-01", {t["key"]})
    assert n == 3


def test_judge_rules():
    assert lab3.judge(149, 0.01, 0.001, 0.02, 0.1, 0.01, 0.01) == "BLOCKED"
    assert lab3.judge(200, 0.0, -0.01, 0.01, 0.1, 0.0, 0.0) == "REJECT"
    assert lab3.judge(200, 0.002, 0.0005, 0.004, 0.1, 0.001, 0.001) == "PASS"
    assert lab3.judge(200, 0.0005, 0.0001, 0.004, 0.1, 0.001, 0.001) == "HOLD_PENDING_FUTURE_OOS"  # rel < 1%
    assert lab3.judge(200, 0.002, 0.0005, 0.004, 0.1, -0.001, 0.001) == "HOLD_PENDING_FUTURE_OOS"
    assert lab3.judge(200, 0.002, -0.0005, 0.004, 0.1, 0.001, 0.001) == "HOLD_PENDING_FUTURE_OOS"


def test_run_end_to_end_small(tmp_path):
    horses = []
    for i in range(30):
        d = f"M{i % 6}"
        horses.append({"horse_name": f"H{i}", "sire": f"S{i % 3}", "dam": d, "damsire": "DS",
                       "runs": [_run(f"202{4 + i % 3}-0{1 + i % 8}-10", "東京", "芝", 1 + i % 9),
                                _run(f"202{4 + i % 3}-0{2 + i % 8}-10", "東京", "ダ", 1 + (i * 7) % 10)]})
    res = lab3.run(_corpus(tmp_path, horses))
    assert res["production_effect"] == "NONE"
    assert res["verdict"] in {"BLOCKED", "REJECT", "PASS", "HOLD_PENDING_FUTURE_OOS"}
    assert res["corpus"]["first_dirt_targets"] == 30


# --- Drive n510（Astra HQ3 JRA CP067 J77）：事前登録との整合（同母・別名だけを兄姉に数える等） ---

def test_same_name_same_dam_other_sire_is_not_a_sibling(tmp_path):
    horses = [
        {"horse_name": "A", "sire": "S", "dam": "D", "damsire": "DS",
         "runs": [_run("2025-02-01", "中山", "ダ", 10)]},
        # 同名・同母・父だけ違う記録（同一馬の表記揺れ）。事前登録「母が同じで馬名が違う」に当たらない
        {"horse_name": "A", "sire": "S_alt", "dam": "D", "damsire": "DS",
         "runs": [_run("2025-01-01", "中山", "ダ", 1), _run("2024-12-01", "中山", "芝", 1)]},
    ]
    h = lab3.load_corpus(_corpus(tmp_path, horses))
    idx = lab3.build_indexes(h)
    t = [x for x in lab3.first_dirt_targets(h)[0] if x["key"] == ("A", "S", "D")][0]
    f = lab3.features(t, h, idx, 0.5, 0.5)
    assert f["sib_d_n"] == 0


def test_real_sibling_still_counted_next_to_same_name_record(tmp_path):
    horses = [
        {"horse_name": "A", "sire": "S", "dam": "D", "damsire": "DS",
         "runs": [_run("2025-02-01", "中山", "ダ", 10)]},
        {"horse_name": "A", "sire": "S_alt", "dam": "D", "damsire": "DS",
         "runs": [_run("2025-01-01", "中山", "ダ", 1)]},
        {"horse_name": "Bro", "sire": "S2", "dam": "D", "damsire": "DS",
         "runs": [_run("2025-01-05", "中山", "ダ", 1)]},
    ]
    h = lab3.load_corpus(_corpus(tmp_path, horses))
    idx = lab3.build_indexes(h)
    t = [x for x in lab3.first_dirt_targets(h)[0] if x["key"] == ("A", "S", "D")][0]
    assert lab3.features(t, h, idx, 0.5, 0.5)["sib_d_n"] == 1


def test_non_integer_finish_or_field_is_not_a_valid_placing():
    base = {"finish": 1, "field_size": 10}
    assert lab3.yrate(base) == 0.0
    for k, bad in (("finish", True), ("finish", 1.01), ("field_size", 7.3), ("field_size", float("inf"))):
        assert lab3.yrate(dict(base, **{k: bad})) is None
    assert lab3.yrate(dict(base, finish=None)) is None   # 欠測は 0 にしない


def test_top3_secondary_brier_only_inside_unit_interval():
    r = lab3._top3_report([1.0, 0.0], [0.8, 0.1])
    assert r["outside"] == 0 and r["brier"] == r["raw_mse"]
    r = lab3._top3_report([1.0, 0.0], [1.2, -0.1])
    assert r["outside"] == 2 and r["brier"] is None and r["bounded_sensitivity"] < r["raw_mse"]


def test_secondary_top3_does_not_change_verdict(tmp_path, monkeypatch):
    horses = []
    for i in range(30):
        d = f"M{i % 6}"
        horses.append({"horse_name": f"H{i}", "sire": f"S{i % 3}", "dam": d, "damsire": "DS",
                       "runs": [_run(f"202{4 + i % 3}-0{1 + i % 8}-10", "東京", "芝", 1 + i % 9),
                                _run(f"202{4 + i % 3}-0{2 + i % 8}-10", "東京", "ダ", 1 + (i * 7) % 10)]})
    c = _corpus(tmp_path, horses)
    res = lab3.run(c)
    monkeypatch.setattr(lab3, "_top3_report", lambda y, p: {"n": len(y), "raw_mse": 99.0, "outside": 0,
                                                            "brier": 99.0, "bounded_sensitivity": 99.0})
    res2 = lab3.run(c)
    assert res["verdict"] == res2["verdict"]
    for k in ("primary_A1_eval_with_sib_dirt", "secondary_A1_all_eval", "secondary_A2_eval_with_sib_any"):
        a, b = dict(res[k]), dict(res2[k])
        a.pop("secondary_top3", None), b.pop("secondary_top3", None)
        assert a == b
    assert res["production_effect"] == "NONE"
