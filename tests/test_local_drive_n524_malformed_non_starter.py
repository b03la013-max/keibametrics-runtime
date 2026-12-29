"""Drive n524（HQ3_LOCAL_CP093 / L108_BAD_CELL、2026-12-29）：取消配列の要素が読めない（null・文字・範囲外）と
_training_target は黙って無視し、取消馬が学習の着順に残っても分からない。学習行は変えず（CP093：一律除外は推奨しない、
まず原本から復元）、training_audit に件数だけを記録する。正常な行では記録のキーも出ない（実データ 0件）。"""
from runtime.local_autopilot import stat_rank as sr
from tests.test_local_stat_rank_fit_audit import _race, _write


def test_counts_malformed_elements():
    assert sr._malformed_non_starters({'non_starters': [2, None, '取消'], 'non_starters_inferred': [99]}) == 3
    assert sr._malformed_non_starters({'non_starters': ['3', 4]}) == 0
    assert sr._malformed_non_starters({}) == 0
    assert sr._malformed_non_starters({'non_starters': None}) == 0


def test_audit_records_but_dataset_unchanged(tmp_path):
    dd = tmp_path / '2026-12-27'
    _write(dd, 'MIZ_04', _race(seed=1), [1, 2, 3], gone=[None])
    _write(dd, 'SAG_08', _race(seed=2), [2, 1, 3], gone=[5])
    trace = []
    rows = sr.dataset(tmp_path, before='2026-12-28', trace=trace)
    assert len(rows) == 2                                   # the training set keeps both races
    a = sr.training_audit(tmp_path, before='2026-12-28')
    assert a['races_with_malformed_non_starters'] == 1 and a['malformed_non_starter_elements'] == 1


def test_clean_data_has_no_new_keys(tmp_path):
    dd = tmp_path / '2026-12-27'
    _write(dd, 'KSM_02', _race(seed=3), [1, 2, 3], gone=[4])
    a = sr.training_audit(tmp_path, before='2026-12-28')
    assert 'malformed_non_starter_elements' not in a and 'races_with_malformed_non_starters' not in a


def test_old_five_field_trace_still_reads():
    a = sr.training_audit(None, trace=[('rev1', 'rev1', [1, 2, 3, 4], {2}, [1, 3])])
    assert a['races'] == 1 and 'malformed_non_starter_elements' not in a
