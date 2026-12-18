from runtime.local_autopilot import shadow_measure as sm


def test_settle_keys_and_refund():
    pay = {'WIN': {'3': 450}, 'TRIO': {'1-3-7': 1200}, 'TRIFECTA': {'3-1-7': 5000}}
    assert sm.settle([('WIN', [3])], pay, set()) == (100, 450, True)
    assert sm.settle([('TRIO', [7, 3, 1])], pay, set()) == (100, 1200, True)
    assert sm.settle([('TRIFECTA', [1, 3, 7])], pay, set()) == (100, 0, False)
    assert sm.settle([('TRIFECTA', [3, 1, 7]), ('WIN', [9])], pay, {9}) == (100, 5000, True)


def test_strategy_counts():
    s = sm.strategies([5, 2, 8, 1, 4, 6], 2)
    assert len(s['TRIO_BOX_top4']) == 4 and len(s['TRIO_◎軸_2-5流し']) == 6
    assert len(s['TRIFECTA_◎→2,3→2-5']) == 6 and s['WIN_1番人気'] == [('WIN', [2])]


def _benter_rows():
    import random
    rng = random.Random(3)
    rows = []
    for i in range(6):
        for _ in range(12):
            q = [rng.random() + 0.1 for _ in range(6)]
            p = [rng.random() + 0.1 for _ in range(6)]
            q = {k + 1: v / sum(q) for k, v in enumerate(q)}
            p = {k + 1: v / sum(p) for k, v in enumerate(p)}
            rows.append((q, p, rng.randint(1, 6), f'2026-12-0{i + 1}'))
    return rows


def test_benter_past_only_ignores_later_days():
    rows = _benter_rows()
    a = sm.benter(rows)
    moved = [(q, p, (w % 6) + 1 if d == '2026-12-06' else w, d) for q, p, w, d in rows]     # only the last day's winners
    b = sm.benter(moved)
    fa, fb = a['past_only']['fits_by_day'], b['past_only']['fits_by_day']
    assert list(fa) == ['2026-12-03', '2026-12-04', '2026-12-05', '2026-12-06'] and fa == fb    # 24 earlier races
    assert a['past_only']['races'] == 48 and a['races'] == 72
    assert a['fits_by_heldout_day'] != b['fits_by_heldout_day']                             # leave-one-day-out moves
    assert a['fits_by_heldout_day']['2026-12-06'] == fa['2026-12-06']                       # last day: same training set


def test_benter_insufficient():
    assert sm.benter([])['status'] == 'INSUFFICIENT'
    one = [r for r in _benter_rows() if r[3] <= '2026-12-02'][:22]
    assert sm.benter(one).get('past_only', {'races': 0})['races'] == 0
