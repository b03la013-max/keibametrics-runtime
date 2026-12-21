"""Future-year boundary using only ephemeral, unsigned ZZZ inputs."""

from datetime import datetime
import json
from unittest.mock import patch

import pytest
import stat_audit as a
from analysis import jra_stat_model_shadow as sm

MONDAY = sm._ts("2027-01-04T18:00:00+09:00")


def fabricated(root, date, number, capture="same"):
    rid = f"KM-JRA-ZZZ-{date}-R{number:02d}"
    ctx = datetime.strptime(date, "%Y%m%d").date().isoformat()
    if capture == "same":
        capture = ctx + "T15:46:00+09:00"
    x = dict(zai_win=65.0, base_final_values=dict.fromkeys(sm.BASE12, 65.0))
    replay = dict(runners={str(i): x for i in [1, 2, 3]})
    skeleton = dict(
        synthetic_only=True,
        race_id=rid,
        prediction_cutoff=ctx + "T14:55:00+09:00",
        scheduled_post_at=ctx + "T15:30:00+09:00",
        final_receipt=dict(receipt=dict(timestamp=ctx + "T14:54:00+09:00")),
        final_prediction_package=dict(index_provenance_replay=replay),
    )
    result = dict(
        synthetic_only=True, race_id=rid, official_result=dict(top3=[1, 2, 3], captured_at=capture)
    )
    for folder, item in (("final_artifacts", skeleton), ("results", result)):
        path = root / "runtime" / folder / (rid + ".json")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(item))
    return rid, capture


def test_2027_monday_training_threshold_and_year_only_walkforward(tmp_path):
    days = [f"202612{day:02d}" for day in range(1, 10)]
    labels = [fabricated(tmp_path, d, r) for d in days for r in range(1, 12)]
    labels.append(fabricated(tmp_path, "20270103", 1))
    labels.append(fabricated(tmp_path, "20270103", 2, "2027-01-05T15:46:00+09:00"))
    labels.append(fabricated(tmp_path, "20270110", 1))
    assert MONDAY.weekday() == 0
    snapshot = sm.training_races("20270104", root=tmp_path, now=MONDAY)
    assert len(snapshot) == 99 and all(x["date"].startswith("2026") for x in snapshot)
    assert sm.refit("2027-01-04", root=tmp_path, now=MONDAY) == dict(status="TOO_FEW_RACES", races=99)
    assert not (tmp_path / "runtime/jra_stat_model_shadow/models").exists()
    assert sm.walkforward("2027-01-03", "2027-01-03", root=tmp_path)["rows"] == []
    assert a.calendar_inventory(labels, "20261001", "20270104", MONDAY) == dict(
        counts={"within_time_window": 100, "future": 1, "outside": 1}, eligibility_granted=False
    )
    # Only change the training loader's year selector in a temporary, specific test double.
    original = type(tmp_path).glob

    def expand(self, pattern):
        assert self == tmp_path / "runtime/final_artifacts" and pattern == "KM-JRA-*-2026*-R*.json"
        return original(self, "KM-JRA-*-????????-R*.json")

    with patch.object(type(tmp_path), "glob", expand):
        revised = sm.training_races("20270104", root=tmp_path, now=MONDAY)
    assert len(revised) == 100 and revised[-1]["race_id"] == labels[-3][0]


def test_known_clock_and_no_clock(tmp_path):
    labels = [
        fabricated(tmp_path, "20261211", 1, None),
        fabricated(tmp_path, "20261211", 2, "2027-01-04T09:00:00Z"),
        fabricated(tmp_path, "20261211", 3, "2027-01-04T09:00:01Z"),
    ]
    before = sm.training_races("20270104", root=tmp_path, now=MONDAY)
    assert {x["race_id"] for x in before} == {labels[0][0], labels[1][0]}
    assert a.calendar_inventory(labels, "20261001", "20270104", MONDAY)["counts"] == dict(
        capture_unknown=1, within_time_window=1, future=1
    )


def test_duplicates_leap_year_malformed_date():
    d = "KM-JRA-ZZZ-"
    labels = [
        (d + y + "-R01", stamp)
        for y, stamp in [
            ("20280229", "2028-02-29T14:00:00+09:00"),
            ("20270229", None),
            ("20270302", "bad"),
            ("20270301", None),
            ("20270301", None),
            ("20270303", "2027-03-02T14:00:00+09:00"),
        ]
    ]
    view = a.calendar_inventory(labels, "20270101", "20281231", sm._ts("2029-01-01T00:00:00Z"))
    assert view["counts"] == dict(
        capture_unknown=1, within_time_window=1, duplicate=2, invalid_id=1, capture_precedes_day=1
    )


@pytest.mark.parametrize(
    "lo,hi,now",
    [
        ("20261201", "20261001", MONDAY),
        ("2026121", "20261202", MONDAY),
        ("20261001", "20270104", MONDAY.replace(tzinfo=None)),
    ],
)
def test_bad_bounds(lo, hi, now):
    with pytest.raises(ValueError):
        a.calendar_inventory([], lo, hi, now)
