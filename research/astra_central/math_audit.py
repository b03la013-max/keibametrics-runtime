"""Recalculate actual Full20 and HSV, isolate sensitivity and algebraic dependencies."""

from collections import defaultdict
from itertools import combinations
import json
import numpy as np
import lab as L
from reduced import reconstruction_errors


def close(x, y):
    if abs(x - y) > 0.000002:
        raise AssertionError((x, y))


def independent(row):
    x = L.values(row)
    for k in L.idx.BASE:
        item = row["canonical_components"][k]
        weights = L.M["index_profiles"][item["profile"]][k]
        items = item["components"]
        mass = sum(weights[v["feature"]] for v in items)
        weighted = sum(weights[v["feature"]] * L.M["category_scale"][v["category"]] for v in items)
        if mass + 1e-12 < L.M["profiles"][item["profile"]]["minimum_index_coverage_weight"]:
            expected = 50 + (weighted - 50 * mass) / sum(weights.values())
        else:
            expected = weighted / mass
        close(x[k], expected)

    def linear(weights):
        return sum(x[k] * v for k, v in weights.items())

    for key, weights in (("ZAI_WIN", L.idx.ZAI_WIN_WEIGHTS), ("ZAI_PLACE", L.idx.ZAI_PLACE_WEIGHTS)):
        close(x[key], linear(weights["v1.2"]))
    f = row["evidence_features"]
    dcr = 0
    for spec in L.M["dcr"].values():
        name = spec["feature"]
        if name not in f and row["career_starts"] == 0:
            name = spec.get("newcomer_fallback_feature")
        if name in f:
            dcr += spec["max_points"] * L.M["category_scale"][f[name]["category"]] / 100
    close(x["DCR"], dcr)
    weak = sorted(x[k] for k in L.M["weak_penalty_major_indices"])
    t0 = (
        sum(
            x[k] * w
            for k, w in zip(L.idx.BASE, [15, 14, 10, 10, 5, 6, 5, 7, 6, 8, 8, 6, 0], strict=True)
        )
        / 100
    )
    t0 -= 0.4 * max(60 - weak[0], 0) + 0.2 * max(65 - weak[1], 0)
    close(x["TPI"], 50 + (t0 - 50) * (0.70 + 0.003 * dcr))
    close(x["SRI"], linear(dict(ZAI_PLACE=0.45, TPI=0.25, RFI=0.1, PRI=0.08, KGI=0.07, BWI=0.05)))
    close(
        x["T3I"], linear(dict(ZAI_PLACE=0.35, TPI=0.2, RFI=0.15, PRI=0.1, GCI=0.08, CFI=0.07, VMI=0.05))
    )
    close(
        x["F3S"],
        linear(dict(ZAI_WIN=0.30, ZAI_PLACE=0.25, TPI=0.25, SRI=0.15))
        + 0.05 * linear(L.M["scenario_fit"]),
    )
    return list(x.values())


def assess():
    rng = L.random.Random(63)
    out = {"seed": 63, "profiles": {}, "weight_totals": {}}
    for label, versions in (("WIN", L.idx.ZAI_WIN_WEIGHTS), ("PLACE", L.idx.ZAI_PLACE_WEIGHTS)):
        out["weight_totals"][label] = {ver: round(sum(w.values()), 8) for ver, w in versions.items()}
    for n, profile in ((0, "NEWCOMER"), (2, "LOW_CAREER"), (6, "ESTABLISHED")):
        weights = L.M["index_profiles"][profile]
        dep = defaultdict(list)
        stats = {}
        for k, mapping in weights.items():
            for feature in mapping:
                dep[feature].append(k)
            minimum = L.M["profiles"][profile]["minimum_index_coverage_weight"]
            jump = (0, None)
            # Non-adversarial constant EXCEPTIONAL feature values. Add one feature at threshold.
            for i in range(len(mapping)):
                for group in combinations(mapping, i):
                    mass = sum(mapping[x] for x in group)
                    if mass + 1e-12 >= minimum:
                        continue
                    add = next(
                        (x for x in mapping if x not in group and mass + mapping[x] + 1e-12 >= minimum),
                        None,
                    )
                    if add is None:
                        continue
                    evidence = {x: L.feature(x, "EXCEPTIONAL") for x in group}
                    before = L.base._weighted_index(k, profile, evidence, L.M)["value"]
                    evidence[add] = L.feature(add, "EXCEPTIONAL")
                    after = L.base._weighted_index(k, profile, evidence, L.M)["value"]
                    if after - before > jump[0]:
                        jump = (
                            after - before,
                            dict(before=before, after=after, present=group, added=add),
                        )
            stats[k] = dict(
                weights=mapping, total=round(sum(mapping.values()), 8), largest_threshold_jump=jump
            )
        rows = [L.runner(i + 1, rng, n, missing=(i % 5) * 0.2) for i in range(500)]
        rows.extend(L.runner(len(rows) + 1, rng, n, constant=c) for c in L.SCALE)
        rows.append(L.runner(511, rng, n, missing=1))
        calculated = []
        for i in range(0, len(rows), 15):
            calculated += L.full(rows[i : i + 15])["runners"]
        data = np.array([independent(r) for r in calculated])
        errors = [reconstruction_errors(L.values(row)) for row in calculated]
        maximum = {k: max(row[k] for row in errors) for k in errors[0]}
        assert max(maximum.values()) <= 2e-6
        corr = np.corrcoef(data.T)
        # A separate sensitivity check restricted to the primitive columns.
        X = data[:, :13]
        base_vif = np.diag(np.linalg.inv(np.corrcoef(X.T)))
        vif13 = {k: round(float(x), 5) for k, x in zip(L.idx.BASE, base_vif)}
        fit15 = np.column_stack([np.ones(len(data)), data[:, :15]])
        coef = np.linalg.lstsq(fit15[:400], data[:400, 15:], rcond=None)[0]
        heldout_error = np.max(abs(fit15[400:] @ coef - data[400:, 15:]), axis=0)
        raw_sensitivity = {}
        for name, blocks in dep.items():
            impact = {b: weights[b][name] * L.idx.ZAI_WIN_WEIGHTS["v1.2"][b] for b in blocks}
            raw_sensitivity[name] = dict(per_base=impact, full_coverage_WIN=sum(impact.values()))
        metrics = {}
        for i, k in enumerate(L.KEYS):
            y = data[:, i]
            others = np.delete(data, i, axis=1)
            design = np.column_stack((np.ones(len(y)), others))
            error = y - design @ np.linalg.lstsq(design, y, rcond=None)[0]
            relative = (error @ error) / sum((y - y.mean()) ** 2)
            metrics[k] = dict(
                low=float(y.min()),
                high=float(y.max()),
                vif=round(float(1 / relative), 3) if relative > 1e-10 else ">=1e10",
            )
        out["profiles"][profile] = dict(
            rows=len(data),
            six_derived_reconstruction_max=maximum,
            reconstructions_exact=sum(max(x.values()) == 0 for x in errors),
            linear15_validation_max=dict(zip(L.KEYS[15:], heldout_error.tolist())),
            vif13=vif13,
            WIN_feature_sensitivity=raw_sensitivity,
            indices=stats,
            stats=metrics,
            duplicated_features={k: v for k, v in dep.items() if len(v) > 1},
            corr_order=L.KEYS,
            correlation=corr.round(5).tolist(),
            rank_at_1e_4=int(np.linalg.matrix_rank(data - data.mean(0), tol=1e-4)),
            no_features=L.values(calculated[-1]),
        )

    def hsv(changed):
        row = dict(
            runner_id="1",
            canonical_components={
                k: dict(
                    value=80 if k == changed else 50,
                    rule_id="SYNTHETIC",
                    source_fact="synthetic",
                    evidence_refs=["SYNTHETIC"],
                    mapping_version="SYNTHETIC",
                )
                for k in L.KEYS
            },
        )
        return L.build_runner_input(row)["hsv"]

    ref = hsv(None)
    matrix = np.array([[(v - ref[key]) / 30 for key, v in hsv(k).items()] for k in L.KEYS])
    out["hsv"] = dict(
        fields=len(ref),
        rank=int(np.linalg.matrix_rank(matrix, tol=1e-6)),
        affected_by={
            k: [x for x, d in zip(ref, diff) if abs(d) > 1e-7] for k, diff in zip(L.KEYS, matrix)
        },
        identical=[
            [a, b]
            for i, a in enumerate(ref)
            for j, b in enumerate(ref)
            if i < j and np.allclose(matrix[:, i], matrix[:, j]) and ref[a] == ref[b]
        ],
    )
    return out


if __name__ == "__main__":
    print(json.dumps(assess(), indent=2, sort_keys=True, allow_nan=False))
