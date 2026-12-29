"""Drive 精読 HQ3_LOCAL_CP077（2026-12-28、l91_stat.patch）：統計順位の学習の記録（training_audit）は、
学習に入った行だけを数え、キューに実効版の明示がない競走は「不明」として別に数える（初版とみなさない）。
学習の入力・係数・順位は変えない（架空データのみ）。"""
import json

from runtime.local_autopilot import stat_rank as sr
from tests.test_local_stat_rank_fit_audit import _race, _write


def test_unknown_effective_is_not_counted_as_rev1(tmp_path):
    dd = tmp_path / '2026-12-27'
    _write(dd, 'NGY_05', _race(seed=1), [1, 2, 3], rev2=True, effective=False)
    q = json.loads((dd / 'queue.json').read_text())
    q['races']['NGY_05'].pop('formal_effective')            # 明示なし
    (dd / 'queue.json').write_text(json.dumps(q))
    a = sr.training_audit(tmp_path, before='2026-12-28')
    assert a['races'] == 1 and a['effective_revision_unknown'] == 1
    assert a['rev2_read_not_effective'] == 0 and a['effective_rev2_not_read'] == 0


def test_rows_outside_the_dataset_are_not_counted(tmp_path):
    dd = tmp_path / '2026-12-27'
    _write(dd, 'SAG_09', _race(seed=2), [1, 2, 3])
    _write(dd, 'SAG_10', _race(seed=3), [4], gone=[])          # 着順が1頭だけ → 学習に入らない
    assert len(sr.dataset(tmp_path, before='2026-12-28')) == 1
    assert sr.training_audit(tmp_path, before='2026-12-28')['races'] == 1


def test_trace_does_not_change_the_dataset(tmp_path):
    dd = tmp_path / '2026-12-27'
    _write(dd, 'KSM_01', _race(seed=4), [1, 2, 3], gone=[5])
    _write(dd, 'OHI_01', _race(seed=5), [2, 1, 3], rev2=True, effective=True)
    trace = []
    a = sr.dataset(tmp_path, before='2026-12-28')
    b = sr.dataset(tmp_path, before='2026-12-28', trace=trace)
    assert [(x[0], x[1], x[2], x[5]) for x in a] == [(x[0], x[1], x[2], x[5]) for x in b]
    assert [t[0] for t in trace] == ['rev1', 'rev2']
    assert sr.race_src(dd, 'OHI_01')[0] == sr._selected_src(dd, 'OHI_01')[0]
