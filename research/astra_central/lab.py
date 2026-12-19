"""Offline reproduction. Fake race and in-memory evidence only. No dispatch."""

from pathlib import Path
import json
import random
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))
from family_authority_guard import resolve_current_authority
import jra_index_provenance_builder as idx
import jra_evidence_to_base_production as base
from jra_static_owner_executable import compile_static_owner
from jra_aki_versions import apply_authorized_v21
from jra_aki_v21_features_r56 import compile_features as compile_features
from jra_krs_input_builder_production import build_runner_input as build_runner_input
import jra_w_width_adoption as width
import minimum_efficient_coverage as mec
from capital_policy import resolve_capital_policy
from datetime import datetime

RACE = "KM-JRA-NKY-20990101-R11"
CUTOFF = "2099-01-01T15:00:00+09:00"
FREEZE = "2099-01-01T14:50:00+09:00"
M = base.load_mapping(ROOT / "mapping/jra_base_index_evidence_mapping_v1.0_20260921.json")
AUTH = resolve_current_authority(ROOT, datetime.fromisoformat("2026-12-17T08:00:00+09:00"))[1]
AKI = AUTH["family_scoped_authority"]["JRA"]["aki_v21_activation"]
POLICY = json.loads((ROOT / AKI["components"]["path"]).read_text())["feature_compiler_policy"]
KEYS = idx.BASE + idx.DERIVED
SCALE = tuple(M["category_scale"])
FEATURES = sorted(
    {f for p in M["index_profiles"].values() for v in p.values() for f in v}
    | {v["feature"] for v in M["dcr"].values() if v.get("feature")}
)


def feature(f, category):
    return dict(
        category=category,
        evidence_refs=["SYNTHETIC:" + f],
        source_fact="synthetic " + f,
        rule_id="SYNTHETIC",
    )


def runner(i, rng, starts=6, constant=None, missing=0):
    features = {
        f: feature(f, constant or rng.choice(SCALE)) for f in FEATURES if rng.random() >= missing
    }
    return dict(runner_id=str(i), name=f"TEST{i}", career_starts=starts, evidence_features=features)


def full(rows):
    request = dict(race_id=RACE, family_id="JRA", prediction_cutoff=CUTOFF, runners=rows)
    return idx.materialize_index_provenance(base.attach_production_ledger_to_request(request, M))


def values(r):
    return {k: r["canonical_components"][k]["value"] for k in KEYS}


def synthetic_source(ids):
    def obs(at):
        return dict(
            observed_at=at,
            production_fact_authority=True,
            source_authority="JRAVAN_DATALAB",
            evidence_refs=["SYNTHETIC"],
            source_fact="synthetic",
            going="良",
            win_odds={i: float(i) + 1 for i in ids},
        )

    return dict(
        family_id="JRA",
        provider="JRAVAN-DATALAB",
        race_id=RACE,
        source_snapshot_sha256="a" * 64,
        source_freeze_at=FREEZE,
        prediction_cutoff=CUTOFF,
        aki_external_observations=[obs("2099-01-01T14:25:00+09:00"), obs(FREEZE)],
    )


def static(q, src):
    owner = compile_static_owner(
        q,
        source_snapshot_sha256=src["source_snapshot_sha256"],
        source_receipt_sha256="b" * 64,
        frozen_at=FREEZE,
        prediction_cutoff=CUTOFF,
    )
    return dict(
        q,
        static_prediction=owner["static_prediction"],
        source_snapshot_sha256=src["source_snapshot_sha256"],
        available_bet_types=["EXACTA", "TRIO", "TRIFECTA"],
        orientation_exclusions=[],
        head_nonselection_reasons={},
    )


def trial(seed, n=10, *, grouped=False):
    rng = random.Random(seed)
    rows = [runner(i, rng) for i in range(1, n + 1)]
    if grouped:
        # Distinct alternative population to challenge the sparse uniform-band result.
        for row in rows:
            level = rng.gauss(3, 1.0)
            for key in row["evidence_features"]:
                category = SCALE[max(0, min(8, round(rng.gauss(level, 1.5))))]
                row["evidence_features"][key] = feature(key, category)
    src = synthetic_source([r["runner_id"] for r in rows])
    q = static(full(rows), src)
    a = apply_authorized_v21(q, src, AUTH, root=ROOT)
    w = width.apply(a, root=ROOT)
    m = mec.build_mec_plan(w, None, strict_head_closure=True, min_stake=100)
    mec.validate_mec_plan(m)
    p, record = width.same_budget_plan(w, m)
    return a, w, m, p, record, resolve_capital_policy(w, p)


if __name__ == "__main__":
    a, w, m, p, rec, c = trial(4)
    print(AUTH["manifest_id"], a["aki_column_selection"]["columns"], w["purchased_heads"])
    print(m["ticket_count"], p["ticket_count"], c["decision"], p["tickets"][0])
