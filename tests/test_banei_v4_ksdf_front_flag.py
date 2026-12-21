"""#810：KSDF の same_front_type は bool の先行フラグで False 同士・不一致も比べる（記録のみ）。"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import ksdf_probe as k  # noqa: E402


def _flag(a, b):
    return k.pair_features({'front_type': a}, {'front_type': b}).get('same_front_type')


def test_bool_flags_all_nine_combinations():
    assert _flag(True, True) is True
    assert _flag(False, False) is True
    assert _flag(False, True) is False
    assert _flag(True, False) is False
    for v in (False, True, None):
        assert _flag(None, v) is None
        assert _flag(v, None) is None


def test_legacy_strings_and_blank_are_unchanged():
    assert _flag('F', 'F') is True
    assert _flag('F', 'S') is False
    assert _flag('', 'F') is None
    assert _flag(' ', 'F') is None


def test_mixed_bool_and_string_is_not_compared():
    assert _flag(True, 'F') is None
