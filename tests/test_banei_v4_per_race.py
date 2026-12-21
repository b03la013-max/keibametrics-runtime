import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'))
import review as R


def test_race_condition_classes():
    c = R.race_condition({'race_name': '五稜郭特別 A2混合', 'post': '19:25'}, 'WET', 10)
    assert c['class'] == 'A' and c['slot'] == 'LATE' and c['field_band'] == '10'
    assert R.race_condition({'race_name': 'ばんえい菊花賞 BG1 3歳', 'post': '14:05'}, 'DRY', 7)['class'] == 'GRADED'
    c = R.race_condition({'race_name': '氏原さんばんばに乗って空へ 2歳 D-6', 'post': '14:05'}, 'DRY', 8)
    assert c['age'] == '2歳' and c['class'] == 'D'
    c = R.race_condition({'race_name': '大輔さん23歳生誕前夜祭 2歳 A-1', 'post': '14:05'}, 'DRY', 8)
    assert c['age'] == '2歳' and c['class'] == 'A'
    assert R.race_condition({'race_name': 'きよし95歳おめでとう記念 2歳 D-5'}, 'DRY', 8)['age'] == '2歳'
    assert R.race_condition({'race_name': '釧路産駒特別 2歳 産地限定'}, 'DRY', 8)['class'] == '産地限定'
    c = R.race_condition({'race_name': 'ばんえいオークス(BG1) 3歳 牝馬オープン定量', 'post': '19:35'}, 'WET', 10)
    assert c['class'] == 'GRADED' and c['age'] == '3歳'          # 重賞の名前に「オープン」が付いても重賞
    assert R.race_condition({'race_name': '冬至特別 オープン'}, 'WET', 10)['class'] == 'オープン'


def test_every_race_gets_a_primary_issue():
    assert R.primary_issue([{'id': 'P1:ROLE_W_MISS', 'level': 'P1'}, {'id': 'P0:NOT_FORMAL', 'level': 'P0'}], 0) == 'P0:NOT_FORMAL'
    assert R.primary_issue([{'id': 'P2:COMPONENT_PFS', 'level': 'P2'}], 250) == 'OK'
    assert R.primary_issue([{'id': 'P2:COMPONENT_PFS', 'level': 'P2'}], 0) == 'P2:TICKET_SELECTION'
    assert R.primary_issue([{'id': 'P2:HIT_BUT_LOSS', 'level': 'P2'}], 40) == 'P2:HIT_BUT_LOSS'


def _rv(cls, w_in, pfs, stake=3000, ret=0):
    f = {k: {'no': i, 'mark': '', 'pop': 1, 'win_rank': 1, 'place_rank': 1, 'hole_rank': 1, 'in_role': w_in}
         for i, k in enumerate(('1', '2', '3'), 1)}
    return {'key': '01', 'order': [1, 2, 3], 'honmei': 1, 'honmei_finish': 1, 'field': 9, 'stake': stake, 'return': ret,
            'pfs': pfs, 'trio_hit': ret > 0, 'exact_hit': False, 'ffl': 'NONE', 'finishers': f, 'proposals': [],
            'condition': {'race_name': 'x', 'class': cls, 'age': None, 'moisture_band': 'WET', 'field_band': '8-9', 'slot': 'MID'},
            'primary': 'OK', 'shadow': {'BASE': {'return': ret}, 'X': {'return': ret + 500}}}


def test_condition_ledger_and_card():
    led = R.condition_ledger([_rv('A', True, 200, 3000, 6000), _rv('A', False, 0), _rv('B', True, 0)])
    assert led['class']['A']['races'] == 2 and led['class']['A']['winner_in_W'] == 1 and led['class']['A']['pfs'] == 100.0
    assert led['class×moisture']['B×WET']['races'] == 1
    md = R.race_card_md(_rv('A', True, 200, 3000, 6000))
    assert 'P0: なし' in md and 'X（+500円）' in md


def test_kiep_missing_rate_excludes_unmeasured_races():
    measured = {'component_health': {'bsi': {'field': 10, 'missing': 1}}}
    unmeasured = {'component_health': {'bsi': {'field': 10, 'missing': 10}}}
    c = R.kiep_summary([measured, unmeasured])['components']['bsi']
    assert c['missing_rate'] == 0.1 and c['unmeasured_races'] == 1


def test_axis2_close_only_in_close_structures():
    import tickets, intel
    q = json.loads((Path(__file__).resolve().parents[1] / 'runtime/banei_autopilot/candidates_queue.json').read_text())['candidates']
    cfg = q['AXIS2_CLOSE']['config']['tpatch']
    assert cfg['FORCE_TRIO_AXIS'] == 2 and 'ONE' not in cfg['FORCE_TRIO_AXIS_STRUCTS']
    assert tickets.FORCE_TRIO_AXIS is None and tickets.FORCE_TRIO_AXIS_STRUCTS is None      # 本番は不変
    rows_one = [{'win_score': s} for s in (100, 80, 79, 78, 77)]
    rows_mixed = [{'win_score': s} for s in (80, 79.5, 79, 78.5, 78)]
    assert intel.race_structure(rows_one) == 'ONE' and intel.race_structure(rows_mixed) == 'MIXED'


def test_primary_issue_prefers_the_real_break_over_record_marks():
    """同着・xdi は記録の印。12/19 5R（NOT_FORMED）・9R（的中 249%）・10R（P2外）で一番の問題を取り違えていた。"""
    xdi, dh = {'id': 'P1:XDI_FINISHER', 'level': 'P1'}, {'id': 'P0:DEAD_HEAT', 'level': 'P0'}
    assert R.primary_issue([xdi, {'id': 'P1:COMPRESSION_LOSS', 'level': 'P1'}], 0) == 'P1:COMPRESSION_LOSS'
    assert R.primary_issue([xdi], 249.3) == 'OK'
    assert R.primary_issue([xdi, {'id': 'P2:HIT_BUT_LOSS', 'level': 'P2'}], 40) == 'P2:HIT_BUT_LOSS'
    assert R.primary_issue([{'id': 'P1:ROLE_P2_MISS', 'level': 'P1'}, xdi, dh], 0) == 'P1:ROLE_P2_MISS'
    assert R.primary_issue([dh, {'id': 'P0:NOT_FORMAL', 'level': 'P0'}], 0) == 'P0:NOT_FORMAL'
    assert R.primary_issue([xdi], 0) == 'P1:XDI_FINISHER'          # 他に原因が無い不的中では残す
    assert R.primary_issue([dh], 0) == 'P0:DEAD_HEAT' and R.primary_issue([dh], 120) == 'OK'
