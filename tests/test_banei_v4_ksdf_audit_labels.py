"""HQ3_BAN_CP009 の #816 追試で返った3点（記録専用の KSDF 研究集計）。
1) 「予定」は結果条件を通過したレビュー数だった → review_files・result_held と分けて数える
2) 文字列 "2" など型の違う版を初版へ黙って振り替えない
3) order=[1,1,3] を集合化して2頭で結合しない"""
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'))
import ksdf_probe as k  # noqa: E402


def _write(root, key, rows, rv, rev2_rows=None):
    d = pathlib.Path(root) / '2020-01-01'
    (d / 'review').mkdir(parents=True, exist_ok=True)
    (d / f'R{key}.json').write_text(json.dumps({'evaluation': {'rows': rows}}))
    if rev2_rows is not None:
        (d / f'R{key}.rev2.json').write_text(json.dumps({'evaluation': {'rows': rev2_rows}}))
    (d / 'review' / f'R{key}.review.json').write_text(json.dumps(rv))


def _rows(odds=None):
    return [{'no': i, 'odds': odds or float(i + 1)} for i in range(1, 7)]


def test_result_side_exclusions_are_counted_apart_from_reviewed(tmp_path):
    _write(tmp_path, '01', _rows(), {'order': [], 'revision': 1})
    _write(tmp_path, '02', _rows(), {'order': [1, 2, 3], 'refund': 100, 'revision': 1})
    _write(tmp_path, '03', _rows(), {'order': [1, 2], 'revision': 1})
    _write(tmp_path, '04', _rows(), {'order': [1, 2, 3, 4], 'revision': 1})
    aud = {}
    out = k.races(tmp_path, aud)
    assert len(out) == 1
    assert aud['review_files'] == 4 and aud['reviewed'] == 1
    assert aud['result_held'] == {'NO_ORDER': 1, 'REFUND': 1, 'ORDER_LT3': 1}


def test_string_revision_is_held_not_read_as_first_version(tmp_path):
    for n, rev in enumerate(['2', 2.0, True, 3, '1']):
        root = tmp_path / f'c{n}'
        _write(root, '01', _rows(), {'order': [1, 2, 3], 'revision': rev}, rev2_rows=_rows(3.0))
        aud = {}
        assert k.races(root, aud) == []
        assert aud['held'] == {'REVISION_TYPE_UNKNOWN': 1} and aud['implicit_revision'] == 0


def test_integer_revisions_and_missing_revision_unchanged(tmp_path):
    _write(tmp_path / 'a', '01', _rows(), {'order': [1, 2, 3], 'revision': 2}, rev2_rows=_rows(3.0))
    _write(tmp_path / 'b', '01', _rows(), {'order': [1, 2, 3], 'revision': 1})
    _write(tmp_path / 'c', '01', _rows(), {'order': [1, 2, 3]})
    oa, ob, oc = k.races(tmp_path / 'a'), k.races(tmp_path / 'b'), k.races(tmp_path / 'c')
    assert all(r['odds'] == 3.0 for r in oa[0]['rows']) and oa[0]['revision_explicit']
    assert ob[0]['revision_explicit'] and oc[0]['revision_explicit'] is False


def test_duplicate_or_non_int_finish_order_is_held_before_join(tmp_path):
    cases = {'ORDER_DUPLICATE': [1, 1, 3], 'ORDER_NOT_INT': [1, '2', 3]}
    for why, order in cases.items():
        aud = {}
        _write(tmp_path / why, '01', _rows(), {'order': order, 'revision': 1})
        assert k.races(tmp_path / why, aud) == []
        assert aud['held'] == {why: 1} and aud['result_unmatched'] == 0
    aud = {}
    _write(tmp_path / 'bool', '01', _rows(), {'order': [True, 2, 3], 'revision': 1})
    assert k.races(tmp_path / 'bool', aud) == [] and aud['held'] == {'ORDER_NOT_INT': 1}


def test_horse_outside_field_still_counts_as_unmatched(tmp_path):
    aud = {}
    _write(tmp_path, '01', _rows(), {'order': [1, 2, 9], 'revision': 1})
    assert k.races(tmp_path, aud) == [] and aud['result_unmatched'] == 1 and aud['held'] == {}
