"""AV（出走取消・競走除外）の発表時刻・馬番を取得時点で確かめる（記録のみ）。

2026-12-28 Astra 6.3 HQ3_JRA_CP066（取消発表が束の取得に間に合わない場合）の架空 2099 年 3 頭の反例を、
中央版精読タスクが記録のみの警告 JRAVAN_AV_UNVERIFIED として固定する。出走集合・版・指数・券面は変えない。
保留（fail-closed）に切り替えるかは実束での発生件数を見てから判断する。データはすべて架空。
"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_jravan_source import J, av, bundle, ent, se  # noqa: E402

CUT = "2099-01-01T15:00:00+09:00"


def card(*records):
    return bundle(AV=ent(list(records)))


def active(art):
    return [r["runner_id"] for r in art["jra_official_runner_universe"]["runners"]]


def av_warnings(art):
    return [w for w in art.get("warnings") or [] if w.startswith(J.AV_UNVERIFIED + ":")]


@pytest.mark.parametrize("stamp", ["12312359", "01010000", "01011449", "01011450"])
def test_av_announced_not_after_collection_has_no_warning(stamp):
    art = J.build_artifact(card(av(2, stamp)), CUT)
    assert active(art) == ["1", "3"]
    assert av_warnings(art) == []
    assert J.verify_artifact_raw(art)[0]


@pytest.mark.parametrize("stamp", ["01011451", "01011500", "01011501"])
def test_av_after_collection_is_recorded_but_universe_unchanged(stamp):
    art = J.build_artifact(card(av(2, stamp)), CUT)
    assert av_warnings(art) == [f"{J.AV_UNVERIFIED}:2:AFTER_COLLECTION"]
    assert active(art) == ["1", "3"]          # 記録のみ：出走集合は従来どおり
    base = J.build_artifact(card(av(2, "01011445")), CUT)
    assert art["errors"] == base["errors"]   # 架空束の既存の欠け（血統・人物）以外は増えない
    assert {k: v for k, v in art.items() if k not in ("warnings", "sources", "raw_source_bundle_sha256", "source_snapshot_sha256")}.keys() == \
        {k for k in base if k not in ("warnings", "sources", "raw_source_bundle_sha256", "source_snapshot_sha256")}
    assert art["jra_official_runner_universe"] == base["jra_official_runner_universe"]
    ok, errs = J.verify_artifact_raw(art)
    assert ok, errs


@pytest.mark.parametrize("stamp", ["00000000", "        ", "01322509", "01011460"])
def test_av_invalid_clock_is_recorded(stamp):
    art = J.build_artifact(card(av(2, stamp)), CUT)
    assert av_warnings(art) == [f"{J.AV_UNVERIFIED}:2:ANNOUNCED_INVALID"]
    assert active(art) == ["1", "3"]


@pytest.mark.parametrize("n", [4, 99])
def test_av_runner_not_on_card_is_recorded(n):
    art = J.build_artifact(card(av(n, "01011445")), CUT)
    assert av_warnings(art) == [f"{J.AV_UNVERIFIED}:{n}:RUNNER_UNKNOWN"]
    assert active(art) == ["1", "2", "3"]


def test_av_other_race_is_ignored():
    other = av(2, "01011501")
    b = bytearray(other)
    b[25:27] = b"12"                          # 26 桁目からのレース番号を 12R に
    art = J.build_artifact(card(bytes(b)), CUT)
    assert av_warnings(art) == [] and active(art) == ["1", "2", "3"]


def test_valid_and_late_records_for_same_runner_both_kept():
    for pair in ((av(2), av(2, "01011501")), (av(2, "01011501"), av(2))):
        art = J.build_artifact(card(*pair), CUT)
        assert av_warnings(art) == [f"{J.AV_UNVERIFIED}:2:AFTER_COLLECTION"]
        assert active(art) == ["1", "3"]


def test_clock_compared_in_absolute_time():
    b = card(av(2, "01011451"))
    b["collected_at"] = "2099-01-01T05:50:00Z"   # = 14:50 JST
    art = J.build_artifact(b, "2099-01-01T06:00:00Z")
    assert av_warnings(art) == [f"{J.AV_UNVERIFIED}:2:AFTER_COLLECTION"]


def test_normal_input_output_identical_without_av():
    art = J.build_artifact(bundle(), CUT)
    assert av_warnings(art) == [] and active(art) == ["1", "2", "3"]


@pytest.mark.parametrize("rev", ["R1", "R2", "R3", "R4", "R5", "R6", "R7"])
def test_all_revisions_regenerate(rev):
    art = J.build_artifact(card(av(2, "01011501")), CUT, rev)
    assert av_warnings(art) == [f"{J.AV_UNVERIFIED}:2:AFTER_COLLECTION"]
    ok, errs = J.verify_artifact_raw(art)
    assert ok, errs


def test_source_built_before_this_warning_still_verifies_with_note():
    art = J.build_artifact(card(av(2, "01011501")), CUT)
    art["warnings"] = [w for w in art["warnings"] if not w.startswith(J.AV_UNVERIFIED)]
    notes = []
    ok, errs = J.verify_artifact_raw(art, notes)
    assert ok, errs
    assert notes == [f"REGENERATION_LATE_WARNING_FAMILY_ABSENT:{J.AV_UNVERIFIED}"]


def test_stored_warning_must_match_exactly():
    art = J.build_artifact(card(av(2, "01011501"), av(4, "01011445")), CUT)
    assert len(av_warnings(art)) == 2
    art["warnings"] = [w for w in art["warnings"] if not w.endswith(":4:RUNNER_UNKNOWN")]
    ok, errs = J.verify_artifact_raw(art)
    assert not ok and "REGENERATION_MISMATCH:warnings" in errs


def test_se_abnormal_and_av_warnings_coexist():
    b = card(av(4, "01011445"))
    b["records"]["SE"] = ent([se(1, "2095100001"), se(2, "2095100002"), se(3, "2095100003", abnormal="8")])
    art = J.build_artifact(b, CUT)
    assert f"{J.AV_UNVERIFIED}:4:RUNNER_UNKNOWN" in art["warnings"]
    assert "JRAVAN_SE_ABNORMAL_UNRECOGNIZED:3:8" in art["warnings"]
    assert active(art) == ["1", "2"]
