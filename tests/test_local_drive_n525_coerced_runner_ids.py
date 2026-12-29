"""Drive n525（HQ3_LOCAL_CP098 / L113_TRAINING_IDS、2026-12-29）：stat_rank.features は馬番を int() で先に整数化するため、
1.7 や true が 1 になり、その後の検査（_training_target の hs 検査）を通ってしまう。学習行と特徴は変えず
（CP098：原本の復元前に行を隔離すると情報を失う恐れ、過去の数値表は元の型を保存していない）、training_audit に件数だけ記録する。"""
from runtime.local_autopilot import stat_rank as sr
from tests.test_local_stat_rank_fit_audit import _race, _write


def test_counts_values_that_are_not_clean_runner_numbers():
    f = {'runners': [{'no': 1}, {'no': '2'}, {'no': 1.7}, {'no': True}, {'horse_no': 3.0}, {'no': '05'}, {'no': 19}]}
    assert sr._coerced_runner_ids(f) == 4                   # 1.7・True・3.0・19（'05' は 5 として読める）
    assert sr._coerced_runner_ids({'runners': [{'no': '1'}, {'no': 2}]}) == 0
    assert sr._coerced_runner_ids(None) == 0


def test_audit_records_but_dataset_unchanged(tmp_path):
    dd = tmp_path / '2026-12-27'
    bad = _race(seed=1)
    bad['runners'][0]['no'] = 1.7                            # int(1.7) == 1：features は 1 番として読む
    _write(dd, 'KNZ_01', bad, [1, 2, 3])
    _write(dd, 'NGY_01', _race(seed=2), [2, 1, 3])
    trace = []
    rows = sr.dataset(tmp_path, before='2026-12-28', trace=trace)
    assert len(rows) == 2 and rows[0][2][0] == 1            # the training rows are as before
    a = sr.training_audit(tmp_path, before='2026-12-28')
    assert a['races_with_coerced_runner_ids'] == 1 and a['coerced_runner_ids'] == 1


def test_clean_data_has_no_new_keys_and_old_traces_read(tmp_path):
    _write(tmp_path / '2026-12-27', 'KSM_02', _race(seed=3), [1, 2, 3])
    a = sr.training_audit(tmp_path, before='2026-12-28')
    assert 'coerced_runner_ids' not in a and 'races_with_coerced_runner_ids' not in a
    a = sr.training_audit(None, trace=[('rev1', 'rev1', [1, 2, 3, 4], {2}, [1, 3], 0)])
    assert a['races'] == 1 and 'coerced_runner_ids' not in a
