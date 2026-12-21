"""Five synthetic replications. Summarise paired effects by independent seed."""

import json
from statistics import mean
from benchmark import run, SEED


def replicate():
    # Includes the original exploratory seed. All others use the same frozen settings.
    runs = [run(seed) for seed in range(SEED, SEED + 5)]
    return summarize(runs)


def summarize(runs):
    aggregate = {}
    for world in runs[0]["worlds"]:
        study = {}
        for metric, measure in (("worlds", "actual_top3_mean_rank"), ("contrasts", "mean")):
            estimates = {}
            for method in runs[0][metric][world]:
                data = [r[metric][world][method][measure] for r in runs]
                estimates[method] = dict(
                    mean=mean(data), minimum=min(data), maximum=max(data), by_seed=data
                )
            study[metric] = estimates
        aggregate[world] = study
    return dict(aggregate=aggregate, runs=runs)


if __name__ == "__main__":
    print(json.dumps(replicate(), indent=2, sort_keys=True, allow_nan=False))
