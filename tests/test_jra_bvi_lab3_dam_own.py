import json
import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime" / "analysis"))
import jra_bvi_lab3_dam_own as a3  # noqa: E402


def test_dam_stats_only_resolved_and_raced():
    assert a3.dam_stats(None) == {"raced": False}
    assert a3.dam_stats({"status": "NO_JRA_UM"}) == {"raced": False}
    assert a3.dam_stats({"status": "AMBIGUOUS", "candidates": 2}) == {"raced": False}
    assert a3.dam_stats({"status": "RESOLVED", "central": [0] * 6, "dirt": [0] * 6})["raced"] is False
    # 壊れた値は出走ありにしない（欠測を 0 や悪い成績にしない）
    assert a3.dam_stats({"status": "RESOLVED", "central": [1, True, 0, 0, 0, 3]})["raced"] is False
    assert a3.dam_stats({"status": "RESOLVED", "central": [1, 0, 0, 0, 0]})["raced"] is False
    s = a3.dam_stats({"status": "RESOLVED", "central": [1, 2, 0, 0, 0, 7], "dirt": [1, 0, 0, 0, 0, 1],
                      "earn_100yen": 5000})
    assert s == {"raced": True, "n": 10, "top3": 3, "dn": 2, "dtop3": 1, "earn": 5000}


def test_a3_extra_shrinks_and_unraced_gets_prior():
    s = {"raced": True, "n": 5, "top3": 5, "dn": 0, "dtop3": 0, "earn": 0}
    e = a3.a3_extra(s, 0.2, 0.1)
    assert e[0] == 1.0 and e[1] == pytest.approx((5 + 5 * 0.2) / 10) and e[2] == pytest.approx(0.1) and e[3] == 0.0
    assert a3.a3_extra({"raced": False}, 0.2, 0.1) == [0.0, 0.2, 0.1, 0.0]
    assert a3.a3_extra({"raced": False}, 0.2, 0.1, dirt=False) == [0.0, 0.2, 0.0]


def test_priors_dedup_and_errors():
    p, pd = a3.priors([{"n": 10, "top3": 2, "dn": 4, "dtop3": 2}, {"n": 10, "top3": 4, "dn": 0, "dtop3": 0}])
    assert p == pytest.approx(0.3) and pd == pytest.approx(0.5)
    with pytest.raises(ValueError):
        a3.priors([])


def _run(date, surface, finish, field=10):
    return {"date": date, "venue": "中山", "surface": surface, "finish": finish, "field_size": field,
            "distance_m": 1800, "race_name": "3歳未勝利"}


def test_end_to_end_small(tmp_path):
    rng = random.Random(1)
    horses, dams = [], {}
    for i in range(400):
        dam = f"D{i}"
        good = i % 2 == 0
        dams[dam] = ({"status": "RESOLVED", "central": [3, 2, 1, 0, 0, 4] if good else [0, 0, 0, 0, 1, 9],
                      "dirt": [1, 1, 0, 0, 0, 1] if good else [0, 0, 0, 0, 0, 3], "earn_100yen": 30000 if good else 100}
                     if i % 5 else {"status": "NO_JRA_UM"})
        year = 2024 if i < 200 else 2026
        fin = rng.randint(1, 5) if good else rng.randint(6, 10)
        horses.append({"horse_name": f"H{i}", "sire": f"S{i % 7}", "dam": dam, "damsire": f"DS{i % 3}",
                       "runs": [_run(f"{year}-0{1 + i % 9}-1{i % 9}", "ダ", fin)]})
    p = tmp_path / "c"
    p.mkdir()
    (p / "x.json").write_text(json.dumps({"horses": horses}, ensure_ascii=False), encoding="utf-8")
    res = a3.run(str(p), {"dams": dams})
    prim = res["primary_A3_eval_dam_raced"]
    assert prim["n"] == 160 and prim["delta"] > 0 and prim["verdict"] in ("PASS", "HOLD_PENDING_FUTURE_OOS")
    assert res["identification"]["eval"] == {"RESOLVED": 160, "NO_JRA_UM": 40}
    # 出力に母ごとの値（着回数・賞金）を含めない
    text = json.dumps(res, ensure_ascii=False)
    assert "30000" not in text and "central" not in text
