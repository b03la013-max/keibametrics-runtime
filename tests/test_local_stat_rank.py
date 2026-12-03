import json
import numpy as np
from runtime.local_autopilot import stat_rank as sr, kiep


def _race(win_idx_strong=True, n=8, seed=0):
    rng = np.random.default_rng(seed)
    runners = []
    for h in range(1, n + 1):
        ind = {i: float(rng.normal(50, 10)) for i in kiep.INDEX_IDS}
        ind[kiep.INDEX_IDS[0]] = 100.0 - 8 * h   # first index decides the order
        runners.append({'no': str(h), 'indices': ind})
    return {'runners': runners}


def test_odds_from_receipt():
    r = {'artifact': {'declared_runner_universe': {'runners': [{'runner_id': '1', 'horse_no': 1, 'win_odds': 2.5},
                                                              {'runner_id': '2', 'horse_no': 2, 'win_odds': 0.0}]}}}
    assert sr._odds(r) == {1: 2.5}


def test_fit_learns_the_informative_index():
    races = []
    for s in range(40):
        f = _race(seed=s)
        hs, X, mk = sr.features(f, {})
        races.append(('2026-12-01', f'K_{s}', hs, X, mk, [1, 2, 3]))
    w = sr.fit(races, 'OWN')
    assert np.argmax(w) == 0 and w[0] > 0
    model = {'OWN': list(w)}
    order, _ = sr.rank(model, _race(seed=99), {}, 'OWN')
    assert order[:3] == [1, 2, 3]


def test_md():
    m = sr.md({'aggregate': {'FORMAL': {'races': 10, 'winner_top1': 30.0, 'winner_top3': 60.0, 'mean_winner_rank': 3.1, 'top3_overlap': 1.5}}})
    assert '独立統計モデル' in m and '正式ランキング' in m
