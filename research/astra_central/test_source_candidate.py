"""All records fabricated in memory. Run with pytest research/astra_central."""

from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "tests"))
import test_jravan_source as f
from source_candidate import build_candidate

J = f.J
CUTOFF = "2099-01-01T15:00:00+09:00"


def master(kind, made="20981231", wins=2):
    if kind == "KS":
        return f.ks("01001", made, wins)
    return f.rec(
        "CH",
        3862,
        {
            3: "1",
            4: made,
            12: "01101",
            42: "テスト調教師",
            705: "2099",
            749: f"{wins:06d}",
            755: "000012",
        },
    )


def pedigree(i, sire="テスト父"):
    return f.rec(
        "UM",
        1609,
        {3: "1", 4: "20981230", 12: f"209510000{i}", 215: sire, 261: "テスト母", 399: "テスト母父"},
    )


def race(**changes):
    recs = {k: f.ent([master(k)]) for k in ("KS", "CH")}
    recs["UM"] = f.ent([pedigree(i) for i in (1, 2, 3)])
    recs.update(changes)
    return f.bundle(**recs)


def baseline(b):
    art = J.build_artifact(b, CUTOFF, "R4")
    assert art["formal_ready"] and not art["errors"]
    assert J.verify_artifact_raw(art) == (True, [])
    return art


def reject(b, error):
    with pytest.raises(J.JravanSourceError, match=error):
        build_candidate(b, CUTOFF)


@pytest.mark.parametrize("when", ["01011451", "01011501", "00000000", "01321510"])
def test_av(when):
    b = race(AV=f.ent([f.av(2, when)]))
    assert [x["runner_id"] for x in baseline(b)["official_runner_universe"]["runners"]] == ["1", "3"]
    reject(b, "AV_AFTER_FREEZE|ANNOUNCED_INVALID")


@pytest.mark.parametrize("when", ["01011450", "12312359"])
def test_boundary_and_year(when):
    b = race(AV=f.ent([f.av(2, when)]))
    b["collected_at"] = "2099-01-01T05:50:00Z"
    assert build_candidate(b, CUTOFF) == baseline(b)


@pytest.mark.parametrize("kind,person", [("KS", "jockey"), ("CH", "trainer")])
def test_master_order(kind, person):
    def wins(b):
        return baseline(b)["jra_official_person_stats"]["runners"]["1"][person]["current_year_flat"][
            "wins"
        ]

    a, b, c = master(kind), master(kind, wins=7), master(kind, "20990101", 9)
    for rows, expected in (([a, b], 7), ([b, a], 2)):
        case = race(**{kind: f.ent(rows)})
        assert wins(case) == expected
        reject(case, "AMBIGUOUS_LATEST")
    for rows in ([a, b, c], [c, b, a], [c, c]):
        case = race(**{kind: f.ent(rows)})
        assert wins(case) == 9
        assert build_candidate(case, CUTOFF) == baseline(case)


@pytest.mark.parametrize("kind", ["KS", "CH"])
@pytest.mark.parametrize("date", ["20981232", "", "20990101"])
def test_bad_master_date(kind, date):
    b = race(**{kind: f.ent([master(kind, date)])})
    b["collected_at"] = "2098-12-31T23:59:59+09:00"
    baseline(b)
    reject(b, "INVALID_DATE|MASTER_AFTER_FREEZE")


@pytest.mark.parametrize(
    "kind,err",
    [
        ("horse", "DUPLICATE_HORSE"),
        ("um", "DUPLICATE:UM"),
        ("past", "DUPLICATE:PAST_SE"),
        ("av", "UNKNOWN_AV_NUMBER"),
        ("ra", "RESULT_RA"),
        ("se", "RESULT_SE"),
    ],
)
def test_id_and_target(kind, err):
    b = race()
    r = b["records"]
    if kind == "horse":
        r["SE"][1] = f.ent([f.se(2, "2095100001")])[0]
    elif kind == "um":
        r["UM"] += f.ent([pedigree(1, "別の父")])
    elif kind == "past":
        r["PAST_SE"] *= 2
    elif kind == "av":
        r["AV"] = f.ent([f.av(4)])
    elif kind == "ra":
        r["RA"] = f.ent([f.ra(kubun="7")])
    elif kind == "se":
        r["SE"][0] = f.ent([f.se(1, "2095100001", kubun="6")])[0]
    a = baseline(b)
    card = a["jra_official_race_card_detail"]["runners"]
    if kind == "past":
        assert card[0]["career_record"]["starts"] == 2
    if kind == "horse":
        assert card[1]["recent_runs"] == card[0]["recent_runs"]
    if kind == "um":
        assert card[0]["sire"] == "別の父"
    reject(b, err)


@pytest.mark.parametrize("post", ["1450", "1505"])
def test_lower_number_does_not_prove_earlier_start(post):
    k = {**f.KEY, 26: "10"}
    b = race(
        SD_RA=f.ent([f.ra(key=k, post=post, kubun="6")]),
        SD_SE=f.ent(
            [f.se(i, f"20951001{i:02d}", key=k, kubun="6", finish=f"{i:02d}") for i in range(1, 4)]
        ),
    )
    assert baseline(b)["jra_official_same_day_results"]["race_count"] == 1
    reject(b, "SD_NOT_STARTED")


def test_missing_timezone():
    b = race()
    b["collected_at"] = "2099-01-01T14:50:00"
    reject(b, "INVALID_INSTANT")


@pytest.mark.parametrize("when", ["01011440", "00000000"])
def test_we_equal_timestamp(when):
    b = race(
        WE=f.ent([f.we(when, "2", "1"), f.we(when, "1", "2")]),
        O1=f.ent([f.o1("01011430", {1: 2, 2: 3, 3: 4}), f.o1("01011445", {1: 2, 2: 3, 3: 4})]),
    )
    reject(b, "AMBIGUOUS_ANNOUNCEMENT:WE")
    # R4 compares dicts when tuple timestamps tie.
    with pytest.raises(TypeError):
        J.build_artifact(b, CUTOFF, "R4")


def test_o1_equal_timestamp():
    old = f.o1("01011430", {1: 2, 2: 3, 3: 4})
    a = f.o1("01011445", {1: 2, 2: 3, 3: 4})
    b = f.o1("01011445", {1: 6, 2: 3, 3: 4})
    for rows, expected in (([old, a, b], 6), ([old, b, a], 2)):
        case = race(O1=f.ent(rows))
        assert baseline(case)["aki_external_observations"][-1]["win_odds"]["1"] == expected
        reject(case, "AMBIGUOUS_ANNOUNCEMENT:O1")


def test_identical_we_entries_do_not_cause_false_alarm():
    x = f.we("01011440", "2", "1")
    b = race(
        WE=f.ent([x, x]),
        O1=f.ent([f.o1("01011430", {1: 2, 2: 3, 3: 4}), f.o1("01011445", {1: 2, 2: 3, 3: 4})]),
    )
    assert build_candidate(b, CUTOFF) == baseline(b)


@pytest.mark.parametrize("kind,end", [("UM", 25), ("KS", 25), ("CH", 25), ("SE", 316)])
def test_rehashed_short_rows(kind, end):
    b = race()
    rows = J.decode_records(b["records"][kind], kind)
    rows[0] = rows[0][:end]
    b["records"][kind] = f.ent(rows)
    a = baseline(b)
    if kind == "UM":
        assert a["jra_official_race_card_detail"]["runners"][0]["sire"] == ""
    reject(b, "TRUNCATED:" + kind)


@pytest.mark.parametrize("kind", ["UM", "PAST_RA", "PAST_SE", "RA", "SE", "HC", "WC"])
def test_creation_by_previous_day_freeze(kind):
    b = race()
    b["collected_at"] = "2098-12-31T23:59:59+09:00"
    if kind in {"HC", "WC"}:
        factory = f.hc if kind == "HC" else f.wc
        b["records"][kind] = f.ent([factory("2095100001", "20981226", "0700", "120", made="20990101")])
    else:
        records = J.decode_records(b["records"][kind], kind)
        records[0] = records[0][:3] + b"20990101" + records[0][11:]
        b["records"][kind] = f.ent(records)
    baseline(b)
    reject(b, "MADE_AFTER_FREEZE:" + kind)


@pytest.mark.parametrize("kind", ["O1", "WH"])
def test_duplicate_position_is_lossy(kind):
    if kind == "O1":
        raw = f.o1("01011445", {1: 2, 2: 4, 3: 9})
        raw = raw[:51] + b"01" + raw[53:]
        assert J.parse_o1(raw)["win"][1][0] == 4
    else:
        raw = f.rec(
            "WH", 846, {3: "1", **f.KEY, 28: "01011410", 36: "01", 74: "456", 81: "01", 119: "501"}
        )
        assert J.parse_wh(raw)["rows"][1][0] == 501
    b = race(**{kind: f.ent([raw])})
    baseline(b)
    reject(b, "DUPLICATE_ENTRY:" + kind)


def test_unknown_horse_in_jockey_change():
    b = race(JC=f.ent([f.jc(7, "01001")]))
    baseline(b)
    reject(b, "UNKNOWN_JC_NUMBER")


def test_expanded_sidecar_preserves_valid_sample():
    import flow

    b = flow.sample()
    assert build_candidate(b, CUTOFF) == baseline(b)


@pytest.mark.parametrize("mark", list(" 0123456789X"))
def test_todays_runner_event_scope(mark):
    b = race()
    row = f.se(2, "2095100002")
    b["records"]["SE"][1] = f.ent([row[:331] + mark.encode("ascii") + row[332:]])[0]
    artifact = baseline(b)
    active = {x["runner_id"] for x in artifact["official_runner_universe"]["runners"]}
    assert active == ({"1", "2", "3"} if mark in " 0" else {"1", "3"})
    if mark in " 0123":
        assert build_candidate(b, CUTOFF) == artifact
    else:
        reject(b, "NON_PRERACE_OR_UNKNOWN_SE_EVENT")
