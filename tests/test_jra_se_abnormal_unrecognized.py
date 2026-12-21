"""SE 異常区分の仕様外の値（8・9・X など）を warnings に記録する（記録のみ・出走集合は従来どおり）。
Astra 6.3 HQ3_JRA_CP018（Drive 精読 2026-12-21）。データは架空。"""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
from test_jravan_source import bundle, ent, se  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime" / "jra_source_runtime"))
import jravan_source as J  # noqa: E402

CUT = "2099-01-01T15:00:00+09:00"


def _art(code):
    b = bundle(SE=ent([se(1, "2095100001"), se(2, "2095100002", abnormal=code), se(3, "2095100003")]))
    return J.build_artifact(b, CUT)


def _active(art):
    return sorted(r.get("horse_no") or r.get("umaban") for r in art["official_runner_universe"]["runners"])


def test_normal_card_has_no_warnings():
    art = J.build_artifact(bundle(), CUT)
    assert art["warnings"] == []


@pytest.mark.parametrize("code", ["1", "2", "3"])
def test_known_pre_start_codes_do_not_warn(code):
    assert _art(code)["warnings"] == []


@pytest.mark.parametrize("code", ["8", "9", "X"])
def test_unrecognized_code_is_warned_and_membership_unchanged(code):
    art = _art(code)
    assert art["warnings"] == [f"JRAVAN_SE_ABNORMAL_UNRECOGNIZED:2:{code}"]
    # 出走集合は従来どおり（取消と同じ扱い）＝本番の挙動は変えない
    assert _active(art) == _active(_art("1"))
    ok, errs = J.verify_artifact_raw(art)
    assert ok, errs


@pytest.mark.parametrize("code", ["4", "5", "6", "7"])
def test_post_start_codes_still_rejected(code):
    with pytest.raises(J.JravanSourceError, match="FUTURE_RESULT"):
        _art(code)
