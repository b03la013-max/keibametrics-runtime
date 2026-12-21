"""#815：KSDF の標本選択が欠測馬の着順に依存しない・第2版の欠落を初版で代用しない（記録専用の研究集計）。"""
import itertools
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'))
import ksdf_probe as k  # noqa: E402


def _write(root, rows, order, revision=1, rev2_rows=None):
    d = pathlib.Path(root) / '2020-01-01'
    (d / 'review').mkdir(parents=True, exist_ok=True)
    (d / 'R01.json').write_text(json.dumps({'evaluation': {'rows': rows}}))
    if rev2_rows is not None:
        (d / 'R01.rev2.json').write_text(json.dumps({'evaluation': {'rows': rev2_rows}}))
    rv = {'order': order}
    if revision is not None:
        rv['revision'] = revision
    (d / 'review' / 'R01.review.json').write_text(json.dumps(rv))


def _rows(missing=None):
    return [{'no': i, 'odds': (None if i == missing else float(i + 1))} for i in range(1, 7)]


def test_missing_price_hold_is_invariant_to_finish_order(tmp_path):
    seen = set()
    for n, top in enumerate(itertools.permutations(range(1, 7), 3)):
        root = tmp_path / f'c{n}'
        _write(root, _rows(missing=6), list(top) + [x for x in range(1, 7) if x not in top])
        aud = {}
        out = k.races(root, aud)
        seen.add((len(out), aud['input_ok'], tuple(sorted(aud['held'].items()))))
    assert seen == {(0, 0, (('MISSING_OR_INVALID_WIN_ODDS', 1),))}


def test_complete_field_is_kept_for_any_order(tmp_path):
    for n, top in enumerate([(6, 2, 3), (1, 2, 3)]):
        root = tmp_path / f'c{n}'
        _write(root, _rows(), list(top) + [x for x in range(1, 7) if x not in top])
        out = k.races(root)
        assert [len(t['rows']) for t in out] == [6]


def test_rev2_missing_is_held_not_substituted(tmp_path):
    _write(tmp_path, _rows(), [1, 2, 3, 4, 5, 6], revision=2)
    aud = {}
    assert k.races(tmp_path, aud) == []
    assert aud['held'] == {'REV2_MISSING': 1}


def test_rev2_present_is_used(tmp_path):
    r2 = [{'no': i, 'odds': 3.0} for i in range(1, 7)]
    _write(tmp_path, _rows(), [1, 2, 3, 4, 5, 6], revision=2, rev2_rows=r2)
    out = k.races(tmp_path)
    assert out and all(r['odds'] == 3.0 for r in out[0]['rows'])


def test_invalid_and_duplicate_inputs_are_held(tmp_path):
    bad = _rows()
    bad[0]['odds'] = 0.5
    _write(tmp_path / 'a', bad, [1, 2, 3])
    dup = _rows()
    dup[1]['no'] = 1
    _write(tmp_path / 'b', dup, [1, 3, 4])
    a, b = {}, {}
    assert k.races(tmp_path / 'a', a) == [] and a['held'] == {'MISSING_OR_INVALID_WIN_ODDS': 1}
    assert k.races(tmp_path / 'b', b) == [] and b['held'] == {'DUPLICATE_OR_MISSING_NO': 1}


def test_implicit_revision_is_counted_separately(tmp_path):
    _write(tmp_path, _rows(), [1, 2, 3, 4, 5, 6], revision=None)
    aud = {}
    out = k.races(tmp_path, aud)
    assert aud['implicit_revision'] == 1 and out[0]['revision_explicit'] is False


def test_pair_expectation_sums_to_three_on_complete_field(tmp_path):
    _write(tmp_path, _rows(), [1, 2, 3, 4, 5, 6])
    import random
    r = k.races(tmp_path)[0]
    assert len(r['rows']) == 6
    assert abs(sum(k.expected_pairs(r['rows'], random.Random(0)).values()) - 3.0) < 1e-9
