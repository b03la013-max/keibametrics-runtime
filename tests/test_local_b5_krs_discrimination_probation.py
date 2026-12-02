import json

import pytest

from runtime.local_autopilot import auto_promote as ap
from runtime.local_autopilot import krs_discrimination as kd


def _receipt(ssr):
    return {'artifact': {'raw_output': {'summary': [{'horse_no': h, 'SSR-W': v} for h, v in ssr.items()]}}}


def test_race_measure_gap_flags_and_winner_rank():
    o = kd.race_measure({1: 0.30, 2: 0.28, 3: 0.20, 4: 0.22}, neutral_share=0.30, order=[3, 1, 2])
    assert o['top1'] == 1 and o['top2'] == 2 and o['gap'] == 0.02
    assert 'LOW_DISCRIMINATION' in o['flags'] and 'NEUTRAL_HEAVY' in o['flags']
    assert o['winner'] == 3 and o['winner_ssr_rank'] == 4 and o['krs_top_won'] is False
    assert 0 < o['norm_entropy'] <= 1
    o2 = kd.race_measure({1: 0.6, 2: 0.2, 3: 0.2}, neutral_share=0.1)
    assert o2['flags'] == [] and o2['krs_top_won'] is None     # unsettled stays None, never False


def test_missing_receipt_is_unmeasured_not_zero():
    o = kd.race_measure({}, neutral_share=None)
    assert o['status'] == 'UNMEASURED' and o['gap'] is None and o['flags'] == []
    assert kd._ssr_w(None) == {} and kd._neutral_share({'numeric_coverage': {}}) is None


def test_write_daily_reads_signed_receipts(tmp_path):
    d = tmp_path / '2026-12-02'
    (d / 'formal').mkdir(parents=True)
    (d / 'formal' / 'OHI_01.krs_run_receipt.json').write_text(json.dumps(_receipt({1: 0.31, 2: 0.29, 3: 0.1})))
    (d / 'formal' / 'OHI_01.full29.json').write_text(json.dumps(
        {'numeric_coverage': {'required_count': 100, 'ruled_neutral_count': 30}}))
    (d / 'formal' / 'OHI_02.krs_run_receipt.json').write_text(json.dumps(_receipt({1: 0.7, 2: 0.1, 3: 0.1})))
    (d / 'OHI_02.result.json').write_text(json.dumps({'order': [1, 2, 3]}))
    o = kd.write_daily(d)
    s = o['summary']
    assert s['races_measured'] == 2 and s['low_discrimination'] == 1 and s['neutral_heavy'] == 1
    assert s['krs_top_won_rest'] == {'settled': 1, 'krs_top_won': 1, 'rate': 1.0}
    assert s['krs_top_won_low']['settled'] == 0
    assert o['production_effect'].startswith('NONE')
    assert (d / 'review' / 'krs_discrimination.md').read_text().startswith('# 2026-12-02')


@pytest.fixture
def _no_owner(monkeypatch):
    monkeypatch.setattr(ap, 'OWNER_PROMOTIONS', [])


def _rows(n, champ, cand):
    out = []
    for i in range(n):
        v = ('OHI', 'KSM')[i % 2]
        r = {'day': '2026-11-22', 'key': f'{v}_{i % 12 + 1:02d}', 'R54_60': (6000, champ[i % len(champ)], champ[i % len(champ)] > 0, 60)}
        for name in ('MIX_P2BOX20', 'MIX_WAXIS_TRIO', 'KEEP_MEC_TRIO20', 'W_PLUS_TOP2POP_60'):
            r[name] = (0, 0, False, 60)
        r['MIX_P2BOX20'] = (6000, cand[i % len(cand)], cand[i % len(cand)] > 0, 60)
        out.append(r)
    return out


def test_probation_records_demote_rule_status(tmp_path, _no_owner):
    good = _rows(120, [0, 3000, 9000], [0, 4000, 9500])
    ap.decide(tmp_path, '2026-11-21', rows_fn=lambda r, s: good)
    rec = ap.decide(tmp_path, '2026-11-25', rows_fn=lambda r, s: good)
    pb = rec['probation']
    assert rec['action'] == 'PROBATION' and pb['demote_met'] is False and pb['status'] == 'KEEP_PROMOTED'
    assert all(rec['detail']['checks'].values())          # reference comparison only
    assert '降格条件不成立' in ap.md(rec)
    few = _rows(50, [0, 3000], [0, 4000])
    assert ap.decide(tmp_path, '2026-11-26', rows_fn=lambda r, s: few)['probation']['status'] == 'KEEP_PROMOTED_UNDER_MIN_RACES'
    bad = _rows(100, [0, 5000, 9000], [0, 3000, 7000])
    rec = ap.decide(tmp_path, '2026-12-10', rows_fn=lambda r, s: bad)
    assert rec['action'] == 'DEMOTE' and rec['probation']['demote_met'] is True and rec['probation']['status'] == 'DEMOTE'
