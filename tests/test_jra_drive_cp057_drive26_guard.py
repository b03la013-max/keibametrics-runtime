"""HQ3_JRA_CP057（Drive 精読 n504）：研究比較 DRIVE26（単独 W・高 ASI）の入力の守り。

Astra j63_asi.patch・j63_input.patch を適用した後の確認。研究用の比較腕だけで、正式予想・W 幅・AKI・購入条件は不変。
- ASI は有限で 0〜100 の数値だけ（NaN・無限・真偽値・101 は保留）
- 人気順は、市場取得 ≦ 入力束の凍結 ≦ 予想締切 で時差付きの時刻がそろい、全馬一意の場合だけ使う（締切後の凍結は保留）
"""
import copy
import sys

import pytest

sys.path.insert(0, "runtime/analysis")
import jra_role_candidate_replay as rc
from test_jra_drive16_kansai_young_growth import _final


def _with_asi(asi):
    g = copy.deepcopy(_final())
    g["static_prediction"]["aki_jra_v21"] = {"axes": {"ASI": asi}}
    return g


@pytest.mark.parametrize("bad", ["nan", float("nan"), float("inf"), "inf", True, 101, -1, "1e999", {"x": 1}])
def test_asi_out_of_domain_holds(bad):
    assert rc.solo_w_asi(_with_asi(bad)) is None


@pytest.mark.parametrize("ok", [0, 75, "80", 100])
def test_asi_in_domain(ok):
    assert rc.solo_w_asi(_with_asi(ok)) == float(ok)


def _snapshot(g, capture, freeze, status="PASS", runners=None):
    rank = [str(h) for h in g["static_prediction"]["ranking"]]
    rows = runners if runners is not None else [
        {"runner_id": r, "popularity_rank": i + 1} for i, r in enumerate(rank)]
    return {"source_freeze_at": freeze,
            "jra_official_market_observation": {"status": status, "captured_at": capture, "runners": rows}}


def _run(monkeypatch, g, snap):
    monkeypatch.setattr(rc, "_drive26_bound_snapshot", lambda f, root=rc.ROOT: snap)
    return rc._drive26_market(g)


def _cut(g):
    g = copy.deepcopy(g)
    g["prediction_cutoff"] = "2026-12-27T10:00:00+09:00"
    return g


def test_market_order_used_only_when_frozen_before_cutoff(monkeypatch):
    g = _cut(_with_asi(80))
    rank = [str(h) for h in g["static_prediction"]["ranking"]]
    ok = _snapshot(g, "2026-12-27T09:59:00+09:00", "2026-12-27T09:59:30+09:00")
    assert _run(monkeypatch, g, ok) == rank
    same = _snapshot(g, "2026-12-27T00:59:00+00:00", "2026-12-27T10:00:00+09:00")
    assert _run(monkeypatch, g, same) == rank


@pytest.mark.parametrize("capture,freeze", [
    ("2026-12-27T09:59:00+09:00", "2026-12-27T11:00:00+09:00"),   # 締切後に凍結した束
    ("2026-12-27T10:01:00+09:00", "2026-12-27T10:02:00+09:00"),   # 締切後の市場
    ("2026-12-27T09:59:00", "2026-12-27T09:59:30+09:00"),         # 時差なし
])
def test_late_or_naive_freeze_holds(monkeypatch, capture, freeze):
    g = _cut(_with_asi(80))
    assert _run(monkeypatch, g, _snapshot(g, capture, freeze)) is None


def test_partial_or_repeated_market_holds(monkeypatch):
    g = _cut(_with_asi(80))
    rank = [str(h) for h in g["static_prediction"]["ranking"]]
    t = ("2026-12-27T09:59:00+09:00", "2026-12-27T09:59:30+09:00")
    part = [{"runner_id": r, "popularity_rank": i + 1} for i, r in enumerate(rank[:-1])]
    assert _run(monkeypatch, g, _snapshot(g, *t, runners=part)) is None
    rep = [{"runner_id": r, "popularity_rank": 1} for r in rank]
    assert _run(monkeypatch, g, _snapshot(g, *t, runners=rep)) is None
    assert _run(monkeypatch, g, _snapshot(g, *t, status="FAIL")) is None
    assert _run(monkeypatch, g, None) is None


@pytest.mark.parametrize("variant", ["same", "utc", "request", "snapshot", "cutoff", "changed", "replaced",
                                     "absent", "renumbered", "issuer", "headcount", "reference"])
def test_drive26_binds_market_to_the_actual_final(tmp_path, variant):
    import json
    from formal_request_validator import canonical_json_sha256

    g = _cut(_with_asi(80))
    rid = g["race_id"] = "KM-JRA-TST-20261227-R01"
    cutoff = g["prediction_cutoff"]
    snap = _snapshot(g, "2026-12-27T09:59:00+09:00", "2026-12-27T09:59:30+09:00")
    snap.update(race_id=rid, prediction_cutoff=cutoff)
    m = snap["jra_official_market_observation"]
    m["official"] = True
    req = {"race_id": rid, "prediction_cutoff": cutoff, "source_snapshot": snap}
    if variant == "utc":
        req["prediction_cutoff"] = "2026-12-27T01:00:00Z"
    elif variant == "request":
        req["race_id"] = rid[:-1] + "2"
    elif variant == "snapshot":
        snap["race_id"] = rid[:-1] + "2"
    elif variant == "cutoff":
        snap["prediction_cutoff"] = "2026-12-27T10:01:00+09:00"
    elif variant == "renumbered":
        m["runners"][0]["horse_no"] = 2
    elif variant == "issuer":
        m["official"] = False
    elif variant == "headcount":
        m["observed_runner_count"] = 0
    elif variant == "reference":
        m["source_detail_sha256"] = "e" * 64
        snap["jra_official_race_card_detail_sha256"] = "f" * 64
    key = "source_snapshot_sha256"
    g[key] = req[key] = canonical_json_sha256(snap)
    if variant == "absent":
        g.pop(key)
    elif variant == "replaced":
        g[key] = "b" * 64
    elif variant == "changed":
        m["runners"][0]["popularity_rank"], m["runners"][1]["popularity_rank"] = 2, 1
    path = tmp_path / "runtime/requests" / (rid + "-LIVE-R1-FORMAL.json")
    path.parent.mkdir(parents=True)
    path.write_text(json.dumps(req))
    expect = [str(h) for h in g["static_prediction"]["ranking"]] if variant in ("same", "utc") else None
    assert rc._drive26_market(g, tmp_path) == expect
