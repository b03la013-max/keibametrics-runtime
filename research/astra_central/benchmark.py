"""Synthetic controls. No external data, no calibrated probability or wagering decisions."""

import json
import numpy as np
import lightgbm as lgb
import lab as L
import ridge_projection
from analysis.jra_stat_model_shadow import fit_A, _pl_nll
from jra_evidence_feature_normalizer_production import market_rank_band

N, TRAIN, TEST = 10, 480, 240
SEED = 63017


def race(rng):
    skill, style, fit, unseen, noise = rng.standard_normal((5, N))
    market = 0.55 * skill + 0.7 * unseen + 0.55 * noise
    rank = np.argsort(np.argsort(-market)) + 1
    rows = []
    # Ordering is unrelated to the latent variables; no finish-based features.
    draws = rng.standard_normal((N, len(L.FEATURES)))
    for i in range(N):
        features = {}
        for j, f in enumerate(L.FEATURES):
            z = 0.4 * skill[i]
            if f in L.M["index_profiles"]["ESTABLISHED"]["PRI"]:
                z = style[i]
            elif f in L.M["index_profiles"]["ESTABLISHED"]["CFI"]:
                z = fit[i]
            elif f in L.M["index_profiles"]["ESTABLISHED"]["HPI"]:
                z = skill[i]
            elif f in L.M["index_profiles"]["ESTABLISHED"]["VMI"]:
                z = market[i]
            cat = L.SCALE[max(0, min(8, round(4 - 1.7 * (z + 0.85 * draws[i, j]))))]
            if f == "market_rank":
                cat = market_rank_band(rank[i], N)
            features[f] = L.feature(f, cat)
        rows.append(
            dict(runner_id=str(i + 1), name=f"TEST{i}", career_starts=6, evidence_features=features)
        )
    q = L.full(rows)
    x = np.array([list(L.values(r).values()) for r in q["runners"]])
    # Common hypothetical fields. Each world generates results only after X.
    latent = np.array(
        [market, skill + 0.6 * fit, 0.35 * skill + 1.5 * np.sign(style) * np.sign(fit), np.zeros(N)]
    )
    order = np.argsort(-(latent + rng.gumbel(size=latent.shape)), axis=1)
    return x, market, order


def metrics(score, y, bootstrap, reference=None):
    ordering = np.argsort(-score, axis=1, kind="stable")
    positions = np.argsort(ordering, axis=1) + 1
    ranks = np.take_along_axis(positions, y[:, :3], axis=1)
    winner = ranks[:, 0]
    out = dict(
        win_top1=float((winner == 1).mean()),
        winner_mrr=float((1 / winner).mean()),
        actual_top3_mean_rank=float(ranks.mean()),
        winner_mean_rank=float(winner.mean()),
        top3_set_recall=float((ranks <= 3).mean()),
    )
    if reference is not None:
        diff = ranks.mean(1) - reference
        out.update(
            paired_top3_rank_minus_zai=float(diff.mean()),
            descriptive_interval=np.quantile(diff[bootstrap].mean(1), [0.025, 0.975]).tolist(),
        )
    return out, ranks.mean(1)


def run(seed=SEED, observe=None):
    rng = np.random.default_rng(seed)
    fields, market, orders = map(np.stack, zip(*(race(rng) for _ in range(TRAIN + TEST))))
    out = dict(seed=seed, train=TRAIN, test=TEST, field=N, worlds={}, diagnostics={}, contrasts={})
    boot = np.random.default_rng(388).integers(0, TEST, (3000, TEST))
    for world, y in zip(["market", "skill_fit", "interaction", "null"], orders.transpose(1, 0, 2)):
        scores = {"market": market[TRAIN:], "ZAI_WIN": fields[TRAIN:, :, L.KEYS.index("ZAI_WIN")]}
        # A transparent interaction positive control, chosen with knowledge of the
        # generator. It is neither a new index nor an out-of-sample discovery.
        cross = np.prod(fields[:, :, [L.KEYS.index(k) for k in ("PRI", "CFI")]] - 64, axis=2)
        out["diagnostics"][world] = {}
        for name, X in (
            ("base12", fields[:, :, :12]),
            ("base13", fields[:, :, :13]),
            ("base13_DCR", fields[:, :, :14]),
            ("basis15", fields[:, :, :15]),
            ("full20", fields),
            ("base13_interaction", np.concatenate((fields[:, :, :13], cross[:, :, None]), axis=2)),
            ("base12_market", np.concatenate((fields[:, :, :12], market[:, :, None]), axis=2)),
        ):
            x = X - X.mean(axis=1, keepdims=True)
            scale = x[:TRAIN].std(axis=(0, 1))
            pack = dict(X=x[:TRAIN], M=np.ones((TRAIN, N), bool), Y=y[:TRAIN, :3])
            beta = fit_A(pack, alpha=0.04, l1=0, scale=scale)
            assert np.all(np.isfinite(beta))
            # Check the solver at the returned beta, including the ridge gradient.
            z = x[:TRAIN] / scale
            _, g = _pl_nll(z @ beta, pack["M"], pack["Y"], 3)
            stationarity = float(np.linalg.norm(np.einsum("rn,rnd->d", g, z) + 0.04 * beta, ord=np.inf))
            out["diagnostics"][world][name] = stationarity
            assert stationarity < 0.001
            scores["PL_" + name] = (x[TRAIN:] / scale) @ beta
            if name == "full20":
                out.setdefault("compression", {})[world] = ridge_projection.audit(
                    fields, L.KEYS, TRAIN, pack["Y"], scale, beta, scores["PL_basis15"]
                )
        for name, x in (("base13", fields[:, :, :13]), ("full20", fields)):
            relevance = np.maximum(3 - np.argsort(y[:TRAIN], axis=1), 0)
            dataset = lgb.Dataset(
                x[:TRAIN].reshape(TRAIN * N, -1), label=relevance.ravel(), group=[N] * TRAIN
            )
            booster = lgb.train(
                dict(
                    objective="lambdarank",
                    num_leaves=9,
                    learning_rate=0.05,
                    min_data_in_leaf=30,
                    verbosity=-1,
                    num_threads=1,
                    deterministic=True,
                    seed=seed,
                    force_col_wise=True,
                ),
                dataset,
                num_boost_round=80,
            )
            scores["LGB_" + name] = booster.predict(
                x[TRAIN:].reshape(TEST * N, -1), num_threads=1
            ).reshape(TEST, N)
        if observe is not None:
            observe(world, {k: v.copy() for k, v in scores.items()}, y[TRAIN:].copy())
        _, ref = metrics(scores["ZAI_WIN"], y[TRAIN:], boot)
        results = {name: metrics(s, y[TRAIN:], boot, ref) for name, s in scores.items()}
        out["worlds"][world] = {k: v[0] for k, v in results.items()}
        out["contrasts"][world] = {}
        for lhs, rhs in (
            ("PL_base13", "PL_base12"),
            ("PL_base13_DCR", "PL_base13"),
            ("PL_full20", "PL_base13_DCR"),
            ("PL_full20", "PL_basis15"),
            ("PL_full20", "PL_base13"),
            ("LGB_full20", "LGB_base13"),
            ("PL_base13_interaction", "PL_base13"),
            ("LGB_full20", "PL_base13_interaction"),
            ("market", "ZAI_WIN"),
            ("PL_base12_market", "market"),
        ):
            delta = results[lhs][1] - results[rhs][1]
            out["contrasts"][world][lhs + " minus " + rhs] = dict(
                mean=float(delta.mean()),
                interval=np.quantile(delta[boot].mean(1), [0.025, 0.975]).tolist(),
            )
    return out


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True, allow_nan=False))
