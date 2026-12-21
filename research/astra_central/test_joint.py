"""Check synthetic flow certificates against enumeration, not the KRS engine."""

from copy import deepcopy
from collections import Counter
from itertools import combinations_with_replacement as multisets, permutations, product
from random import Random

import pytest
import joint_audit as j

IDS = [1, 2, 3, 4]


def audit(obj):
    return j.assess(obj, IDS, scope=j.SCOPE)


def test_exhaustive_small_corpus():
    checked = valid = 0
    ids = range(1, 5)
    for n in range(1, 4):
        for ordered_pairs in multisets(permutations(ids, 2), n):
            pairs = Counter(ordered_pairs)
            remaining = [[i for i in ids if i not in pair] for pair in ordered_pairs]
            possible = {tuple(sorted(t)) for t in product(*remaining)}
            for seq in multisets(ids, n):
                checked += 1
                t = {i: seq.count(i) for i in ids}
                row_ok = all(t[i] + sum(v for pair, v in pairs.items() if i in pair) <= n for i in ids)
                if not row_ok:
                    assert seq not in possible
                    continue
                valid += 1
                compatible = seq in possible
                assert (not j.subset_limits(pairs, t, n)) == compatible
                assert (j.complete_pair_flow(pairs, t, {}) == n) == compatible
    assert checked == 12 * 4 + 78 * 10 + 364 * 20
    assert valid > 0


def brute(counted_pairs, targets, fixed):
    choices = [[i for i in targets if i not in pair] for pair in counted_pairs]
    for chosen in product(*choices):
        if Counter(chosen) != Counter(targets):
            continue
        cells = Counter((*p, t) for p, t in zip(counted_pairs, chosen, strict=True))
        if all(cells[k] == v for k, v in fixed.items()):
            return True
    return False


def test_fixed_triples_and_zeros_unchanged():
    rng = Random(631217)
    ids = range(1, 6)
    observed = set()
    for _ in range(180):
        n = rng.randint(1, 6)
        pairs = rng.choices(list(permutations(ids, 2)), k=n)
        actual = [rng.choice([i for i in ids if i not in pair]) for pair in pairs]
        targets = {i: actual.count(i) for i in ids}
        cells = Counter((*p, t) for p, t in zip(pairs, actual, strict=True))
        fixed = {k: rng.choice([0, v]) for k, v in cells.items()}
        expected = brute(pairs, targets, fixed)
        observed.add(expected)
        assert (j.complete_pair_flow(Counter(pairs), targets, fixed) == n) == expected
    assert observed == {True, False}


def test_same_margins_contradictory_pairs():
    a, b = j.fixture(), j.fixture(cross=True)
    assert a["summary"] == b["summary"]
    assert audit(a)["shortage"] == 700 and audit(b)["shortage"] == 0
    assert audit(j.fixture(amount=1400))["shortage"] == 0
    assert audit(j.fixture(amount=1401))["shortage"] == 2
    assert j.assess(a, IDS)["state"] == "UNKNOWN"
    a["top_exacta_occurrence"] = a["top_exacta_occurrence"][:2]
    assert audit(a)["reason"] == "SUBSET_OVERFLOW"
    a["top_exacta_occurrence"] = a["top_exacta_occurrence"][:1]
    assert audit(a)["state"] == "UNKNOWN"
    a["top_exacta_occurrence"] = []
    assert audit(a)["state"] == "UNKNOWN"


def test_filled_or_unreported_triple_is_different():
    x = j.output(5000, IDS, {(1, 2): 5000}, {3: 2500, 4: 2500})
    assert audit(x)["state"] == "COMPATIBLE"
    x["top_trifecta_occurrence"] = [dict(W=1, P2=2, P3=3, count=0, frequency=0)]
    assert audit(x)["shortage"] == 2500
    x["top_trifecta_occurrence"][0].update(count=2500, frequency=0.5)
    assert audit(x)["state"] == "COMPATIBLE"
    x["top_trifecta_occurrence"][0].update(count=2501, frequency=0.5002)
    assert audit(x)["reason"] == "MARGINAL_OVERFLOW"


@pytest.mark.parametrize(
    "change,reason",
    [
        ({"SSR-W": 0.2502}, "COLUMN_TOTAL"),
        ({"SSR-W": 0.25001}, "PRECISION_OR_POOL_UNCONFIRMED"),
        ({"SSR-P2": True}, "FREQUENCY_TYPE"),
        ({"SSR-P2": float("inf")}, "FREQUENCY_VALUE"),
        ({"SSR-W": -0.1}, "FREQUENCY_RANGE"),
        ({"SSR-T3": 0.4}, "TOP_THREE_IDENTITY"),
        ({"horse_no": False}, "ROW_IDS"),
        ({"horse_no": 2}, "ROW_IDS"),
    ],
)
def test_invalid_summary(change, reason):
    obj = j.fixture()
    obj["summary"][0].update(change)
    assert audit(obj)["reason"] == reason


@pytest.mark.parametrize(
    "change,reason",
    [
        ({"count": True}, "CELL_COUNT"),
        ({"count": 1101}, "CELL_COUNT"),
        ({"W": 1, "P2": 1}, "ORDER_IDS"),
        ({"W": 10}, "ORDER_IDS"),
        ({"P2": True}, "ORDER_IDS"),
        ({"frequency": 1.1}, "FREQUENCY_RANGE"),
    ],
)
def test_invalid_pair(change, reason):
    obj = j.fixture()
    obj["top_exacta_occurrence"][0].update(change)
    assert audit(obj)["reason"] == reason


def test_unconfirmed_and_duplicate_table():
    obj = j.fixture()
    old = deepcopy(obj)
    assert j.assess(obj, IDS)["state"] == "UNKNOWN"
    assert audit(obj)["state"] == "INCOMPATIBLE"
    assert obj == old
    obj["top_exacta_occurrence"].append(dict(obj["top_exacta_occurrence"][0]))
    assert audit(obj)["reason"] == "DUPLICATE_CELL"
    obj["top_exacta_occurrence"].pop()
    obj["top_trifecta_occurrence"] = [dict(W=1, P2=2, P3=3, count=1101, frequency=0.2202)]
    assert audit(obj)["reason"] == "TRIPLE_ABOVE_PAIR"
    del obj["summary"][0]["SSR-P2"]
    assert audit(obj)["state"] == "UNKNOWN"


def test_evidence_source_and_two_counters():
    record = j.run()
    assert not record["engine_executed"] and not record["forward_admissions"]
    assert record["source_grid"] == {
        "orders": 720,
        "no_third_proposal": 690,
        "CURRENT_PURCHASE": 8,
        "CURRENT_PROTECT": 14,
        "KRS_ACTIONABLE_PAIR": 8,
        "mismatch": 14,
        "third_proposals": 30,
    }
    a, b, c = record["pair_origin"]
    assert [v["conflict"] for v in (a, b, c)] == [True, False, False]
    assert [v["new_pair"] for v in (a, b, c)] == [False, False, True]
    assert all(v["same_mec"] and v["production_effect"] == "NONE" for v in (a, b, c))
    for k, r in record["panels"].items():
        assert r["clustered"]["shortage"] == int(k) * 14 // 100
        assert r["crossed"]["shortage"] == 0
