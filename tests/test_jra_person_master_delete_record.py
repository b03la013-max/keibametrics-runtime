"""KS・CH（騎手・調教師マスタ）のデータ区分（ヘッダ 3 桁目）が 0＝削除の行が計算に使われるとき、warnings に記録する（記録のみ）。
Astra 6.3 HQ3_JRA_CP020（Drive 精読 2026-12-21）：3 桁目のデータ区分は 17 桁目の抹消区分とは別。データは架空。"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_jravan_source import bundle, ch, ent, ks  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime" / "jra_source_runtime"))
import jravan_source as J  # noqa: E402

CUT = "2099-01-01T15:00:00+09:00"


def _del(row: bytes) -> bytes:
    """データ区分（3 桁目）だけを 0（削除）に替える。"""
    return row[:2] + b"0" + row[3:]


def _wins(art, role):
    return art["jra_official_person_stats"]["runners"]["1"][role]["current_year_flat"]["wins"]


def test_normal_person_rows_do_not_warn():
    art = J.build_artifact(bundle(KS=ent([ks("01001", "20981230", 7)]), CH=ent([ch("01101", "20981230", 9)])), CUT)
    assert art["warnings"] == []
    # 抹消区分（17 桁目）が 1 でもデータ区分が 1 なら警告しない
    art = J.build_artifact(bundle(KS=ent([ks("01001", "20981230", 7, kubun="1")])), CUT)
    assert art["warnings"] == []


@pytest.mark.parametrize("kind,make,code,role", [("KS", ks, "01001", "jockey"), ("CH", ch, "01101", "trainer")])
def test_latest_delete_row_is_warned_and_values_unchanged(kind, make, code, role):
    plain = make(code, "20981230", 7)
    dele = _del(plain)
    a0 = J.build_artifact(bundle(**{kind: ent([plain])}), CUT)
    a1 = J.build_artifact(bundle(**{kind: ent([dele])}), CUT)
    assert a1["warnings"] == [f"JRAVAN_PERSON_MASTER_DELETE_RECORD:{kind}:{code}"]
    # 値は従来どおり（記録のみ。除く・保留は実例を見てから）
    assert _wins(a1, role) == _wins(a0, role) == 7
    ok, errs = J.verify_artifact_raw(a1)
    assert ok, errs


def test_older_delete_row_not_used_does_not_warn():
    """削除行が古い作成日で、最新の通常行が使われるなら警告しない（R4 以降）。"""
    old_del, new = _del(ks("01001", "20980101", 3)), ks("01001", "20981230", 7)
    for order in ([old_del, new], [new, old_del]):
        art = J.build_artifact(bundle(KS=ent(order)), CUT)
        assert art["warnings"] == [] and _wins(art, "jockey") == 7


def test_r3_uses_last_row_and_warns_only_if_that_row_is_delete():
    new, old_del = ks("01001", "20981230", 7), _del(ks("01001", "20980101", 3))
    art = J.build_artifact(bundle(KS=ent([new, old_del])), CUT, "R3")
    assert _wins(art, "jockey") == 3
    assert art["warnings"] == ["JRAVAN_PERSON_MASTER_DELETE_RECORD:KS:01001"]
    assert J.verify_artifact_raw(art)[0]


def test_person_delete_codes_helper():
    a, b = ks("01001", "20981230", 1), _del(ks("01002", "20981230", 1))
    assert J.person_delete_codes([a, b]) == ["01002"]
    assert J.person_delete_codes([b, a]) == ["01002"]
    assert J.person_delete_codes([]) == []
