"""Astra 6.3 HQ3_JRA_CP021（Drive 精読 2026-12-21、#747 コメント 7906359046）。
①同じコード・同じ最新作成日に通常行と削除行が並ぶと、選ばれた通常行には削除の印が無く警告が出なかった → 競合の警告を記録（記録のみ）。
②後から足した記録のみの警告の系統は、足す前に作った SOURCE を作り直すと warnings だけ食い違った → 保存物にその系統が無いときは
  作成版を「足す前」と確定して比べず notes に残す。保存物に 1 件でもあれば完全一致で比べる。データは架空。"""
import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_jravan_source import bundle, ch, ent, ks  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime" / "jra_source_runtime"))
import jravan_source as J  # noqa: E402

CUT = "2099-01-01T15:00:00+09:00"


def _del(row: bytes) -> bytes:
    return row[:2] + b"0" + row[3:]


def _wins(art, role):
    return art["jra_official_person_stats"]["runners"]["1"][role]["current_year_flat"]["wins"]


@pytest.mark.parametrize("kind,make,code,role", [("KS", ks, "01001", "jockey"), ("CH", ch, "01101", "trainer")])
def test_same_day_normal_and_delete_conflict_is_warned_values_unchanged(kind, make, code, role):
    plain = make(code, "20981230", 7)
    dele = _del(make(code, "20981230", 7))
    base = J.build_artifact(bundle(**{kind: ent([plain])}), CUT)
    for order in ([plain, dele], [dele, plain]):
        art = J.build_artifact(bundle(**{kind: ent(order)}), CUT)
        # R5 以降は内容の大きい方（データ区分 1 > 0）＝通常行を使う。値は従来どおり
        assert _wins(art, role) == _wins(base, role) == 7
        assert art["warnings"] == [f"JRAVAN_PERSON_MASTER_DELETE_CONFLICT:{kind}:{code}"]
        assert art["jravan_provenance"]["person_master_same_made_conflicts"] == 1
        ok, errs = J.verify_artifact_raw(art)
        assert ok, errs


def test_conflict_helper_r4_and_r5():
    plain, dele = ks("01001", "20981230", 7), _del(ks("01001", "20981230", 7))
    # R4 は後の行：削除行が後なら削除行が選ばれる（DELETE_RECORD の側）ので競合の警告は出さない
    assert J.person_delete_conflict_codes([plain, dele]) == []
    assert J.person_delete_conflict_codes([dele, plain]) == ["01001"]
    assert J.person_delete_conflict_codes([plain, dele], deterministic_tie=True) == ["01001"]
    # 古い作成日の削除行は競合ではない
    assert J.person_delete_conflict_codes([_del(ks("01001", "20980101", 3)), plain], deterministic_tie=True) == []
    assert J.person_delete_conflict_codes([]) == []


def test_r3_has_no_conflict_warning():
    plain, dele = ks("01001", "20981230", 7), _del(ks("01001", "20981230", 7))
    art = J.build_artifact(bundle(KS=ent([dele, plain])), CUT, "R3")
    assert art["warnings"] == []


def test_normal_input_unchanged():
    art = J.build_artifact(bundle(KS=ent([ks("01001", "20981230", 7)]), CH=ent([ch("01101", "20981230", 9)])), CUT)
    assert art["warnings"] == []
    notes = []
    assert J.verify_artifact_raw(art, notes) == (True, [])
    assert notes == []


@pytest.mark.parametrize("warning_prefix", ["JRAVAN_PERSON_MASTER_DELETE_RECORD:KS:", "JRAVAN_PERSON_MASTER_DELETE_CONFLICT:KS:"])
def test_artifact_made_before_late_family_regenerates_with_note(warning_prefix):
    plain, dele = ks("01001", "20981230", 7), _del(ks("01001", "20981230", 7))
    rows = [dele] if "RECORD" in warning_prefix else [plain, dele]
    art = J.build_artifact(bundle(KS=ent(rows)), CUT)
    assert art["warnings"] == [warning_prefix + "01001"]
    # 系統を足す前の作成物を模す：warnings が空
    old = copy.deepcopy(art)
    old["warnings"] = []
    notes = []
    ok, errs = J.verify_artifact_raw(old, notes)
    assert ok, errs
    assert notes == [f"REGENERATION_LATE_WARNING_FAMILY_ABSENT:{warning_prefix.split(':')[0]}"]
    # 系統が 1 件でも保存物にあれば完全一致で比べる（別コードの警告を消すと不一致）
    both = J.build_artifact(bundle(KS=ent(rows + [_del(ks("01002", "20981230", 1))])), CUT)
    if "CONFLICT" in warning_prefix:
        cut = copy.deepcopy(both)
        cut["warnings"] = [w for w in cut["warnings"] if not w.startswith("JRAVAN_PERSON_MASTER_DELETE_RECORD")] + \
            ["JRAVAN_PERSON_MASTER_DELETE_RECORD:KS:09999"]
        assert not J.verify_artifact_raw(cut)[0]
    tampered = copy.deepcopy(both)
    tampered["warnings"] = [w for w in tampered["warnings"] if not w.endswith("01001")]
    if tampered["warnings"] != both["warnings"]:
        ok2, errs2 = J.verify_artifact_raw(tampered)
        fam = warning_prefix.split(":")[0]
        if any(w.startswith(fam) for w in tampered["warnings"]):
            assert not ok2 and "REGENERATION_MISMATCH:warnings" in errs2


def test_non_late_warning_difference_still_fails():
    art = J.build_artifact(bundle(KS=ent([ks("01001", "20981230", 7)])), CUT)
    bad = copy.deepcopy(art)
    bad["warnings"] = ["SOMETHING_ELSE"]
    ok, errs = J.verify_artifact_raw(bad)
    assert not ok and "REGENERATION_MISMATCH:warnings" in errs
