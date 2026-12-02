import json

from runtime.local_autopilot import input_skew as sk

RACE = {'distance': 1400, 'surface': 'DIRT', 'going': '重', 'race_name': 'C3 一'}


def _pred(ranked=(1, 2, 3, 4), scratched=()):
    return {'race': dict(RACE), 'active_runners': len(ranked), 'scratched': list(scratched),
            'prediction': {'ranking': [{'no': n} for n in ranked]}}


def _bf(n=4, status=None, **hdr):
    status = status or {}
    rows = [{'number': str(i), 'order': '-' if i in status else str(i), 'lead': status.get(i, '')} for i in range(1, n + 1)]
    return {'header': dict(RACE, **hdr), 'rows': rows}


def _res(dnf=(), tickets=()):
    return {'order': [1, 2, 3], 'did_not_finish': list(dnf), 'tickets': list(tickets), 'pfs': 100.0, 'win_hit': 1}


def test_match_unknown_and_field_diffs():
    assert sk.race_skew(_pred(), _res(), _bf())['status'] == 'MATCH'
    assert sk.race_skew(_pred(), _res(), None)['status'] == 'UNKNOWN'
    e = sk.race_skew(_pred(), _res(), _bf(going='不良', distance=1500, race_name='C3  一'))
    assert e['reasons'] == ['DISTANCE', 'GOING'] and e['diff']['going'] == ['重', '不良']   # whitespace normalised
    e = sk.race_skew(_pred(ranked=(1, 2, 3)), _res(), _bf(n=4))
    assert e['reasons'] == ['FIELD_SIZE'] and e['diff']['field_size'] == [3, 4]


def test_nonstarter_filed_as_dnf_counts_missed_refund():
    t = [{'b': '1-4 / 1-2', 'k': 'ワイド'}, {'b': '1-2-4 / 2-3-4 / 1-2-3', 'k': '三連複'}]
    e = sk.race_skew(_pred(), _res(dnf=[4], tickets=t), _bf(status={4: '除外'}))
    assert e['reasons'] == ['NONSTARTER_AS_DNF'] and e['refund_missed_yen'] == 300
    # a real 競走中止 is not a refund
    assert sk.race_skew(_pred(), _res(dnf=[4], tickets=t), _bf(status={4: '中止'}))['status'] == 'MATCH'
    # out before the freeze (not among the ranked runners): label only, no money, no field-size diff
    e = sk.race_skew(_pred(ranked=(1, 2, 3)), _res(dnf=[4], tickets=t), _bf(status={4: '取消'}))
    assert e['reasons'] == ['PRE_FREEZE_LABEL'] and e['refund_missed_yen'] == 0


def test_daily_files_and_previous_day(tmp_path):
    root = tmp_path
    for d in ('2026-11-30', '2026-12-01'):
        dd = root / d
        dd.mkdir()
        (dd / 'OHI_01.json').write_text(json.dumps(_pred()))
        (dd / 'OHI_01.result.json').write_text(json.dumps(_res(dnf=[4], tickets=[{'b': '1-4'}])))
    bd = root / 'backfill' / 'results' / '2026-11-30'
    bd.mkdir(parents=True)
    (bd / 'OHI_01.json').write_text(json.dumps(_bf(status={4: '取消'})))
    today, prev = sk.write_daily(root / '2026-12-01', root / 'backfill' / 'results')
    assert today['unknown'] == 1 and today['compared'] == 0
    assert prev['day'] == '2026-11-30' and prev['refund_missed_yen'] == 100
    assert prev['without_hard_mismatch']['races'] == 0 and prev['hard_mismatch_only']['races'] == 1
    md = (root / '2026-11-30' / 'review' / 'input_skew.md').read_text()
    assert 'NONSTARTER_AS_DNF' in md and '100円' in md
