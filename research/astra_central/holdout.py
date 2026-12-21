"""Evaluate the twelve fixed synthetic follow-up seeds separately from the first five."""

import json
import numpy as np
from benchmark import run, SEED
from replication import summarize
import placebo as P


def follow(seeds):
    runs = []
    controls = []

    def capture(world, scores, y):
        if world == "null":
            controls.append((scores, y))

    for seed in seeds:
        runs.append(run(seed, observe=capture))
        assert len(controls) == len(runs)
    aggregate = summarize(runs)
    outcomes = np.concatenate([y for _, y in controls])
    values = {k: np.concatenate([a[k] for a, _ in controls]) for k in controls[0][0]}
    contrasts = aggregate["aggregate"]["null"]["contrasts"]
    tests = {}
    for name, summary in contrasts.items():
        lhs, rhs = name.split(" minus ")
        result = P.test_pair(values[lhs], values[rhs], outcomes)
        assert abs(summary["mean"] - result["mean"]) < 1e-12
        tests[name] = result
    adjusted = P.holm({k: v["p_two_sided"] for k, v in tests.items()})
    for key, v in tests.items():
        v["holm_10"] = adjusted[key]
    assert len(tests) == 10 and len(values) == 11
    return aggregate, tests


def audit():
    discovery, before = follow(range(SEED, SEED + 5))
    held, after = follow(range(63101, 63113))
    return discovery, dict(
        protocol="b8f3ca462e989cf348ea333ea0a50137b2edae47",
        synthetic_only=True,
        preregistered_production=False,
        exploratory_null=before,
        followup_null=after,
        followup=held,
    )


if __name__ == "__main__":
    print(json.dumps(audit(), sort_keys=True, allow_nan=False))
