"""Fabricated branch interventions. Never look at stored races or historical evidence."""

from copy import deepcopy
from contextlib import redirect_stdout, redirect_stderr
from io import StringIO
import json
import lab as L
import test_source_candidate as t
from jra_zero_touch_source_index_orchestrator import build_source_runner_stubs
from jra_source_to_evidence_features import attach_source_features_to_request
from jra_krs_input_builder_production import build_krs_input
from unittest.mock import patch
from jra_pedigree_corpus import build_corpus
from tempfile import TemporaryDirectory

f = t.f


def edit(row, fields):
    out = bytearray(row)
    for start, value in fields.items():
        value = value.encode("cp932")
        out[start - 1 : start - 1 + len(value)] = value
    return bytes(out)


def sample():
    b = t.race()
    records = b["records"]
    past, entries, same, finished = [], [], [], []
    for day in ("1202", "1120", "1103", "1017", "0924"):
        key = {**f.KEY, 12: "2098", 16: day, 26: "05"}
        past.append(edit(f.ra(key=key, kubun="7"), {884: "08"}))
        for i in range(1, 4):
            row = f.se(i, f"209510000{i}", key=key, kubun="7", finish=f"{i:02d}")
            entries.append(
                edit(row, {339: "1099", 352: f"{i:02d}" * 4, 364: f"{i:02d}", 391: "345", 532: "+003"})
            )
    for no in ("01", "02"):
        key = {**f.KEY, 26: no}
        same.append(edit(f.ra(key=key, kubun="6", post="1100" if no == "01" else "1140"), {884: "06"}))
        for i in range(1, 7):
            row = f.se(i, f"20951{no}00{i}", key=key, kubun="6", finish=f"{i:02d}")
            finished.append(edit(row, {352: f"{i:02d}" * 4, 391: "343"}))
    w = {3: "1", **f.KEY, 28: "01011400"}
    for i in range(3):
        p = 36 + i * 45
        w.update({p: f"{i + 1:02d}", p + 38: "484", p + 41: "+", p + 42: "004"})
    records.update(
        PAST_RA=f.ent(past),
        PAST_SE=f.ent(entries),
        SD_RA=f.ent(same),
        SD_SE=f.ent(finished),
        O1=f.ent([f.o1("01011430", {1: 2, 2: 4, 3: 9}), f.o1("01011445", {1: 2.1, 2: 4, 3: 9})]),
        WH=f.ent([f.rec("WH", 846, w)]),
        WE=f.ent([f.we("01011440", "2", "1")]),
        HC=f.ent([f.hc("2095100001", "20981226", "0700", "127")]),
        WC=f.ent([f.wc("2095100002", "20981226", "0700", "115")]),
        KS=f.ent([edit(t.master("KS", wins=8), {1066: "000040"})]),
        CH=f.ent([edit(t.master("CH", wins=6), {755: "000034"})]),
        JC=f.ent([f.jc(1, "01001", before_code="01002")]),
        TC=f.ent([f.tc("1530")]),
    )
    b["keibabook_final_workouts"] = [
        f.kbid(1, "20981226", "坂", 12.7),
        f.kbid(2, "20981226", "ＣＷ", 11.5),
    ]
    return b


def compile_bundle(b, *, synthetic_population=None):
    src = t.J.build_artifact(b, L.CUTOFF)
    assert t.J.verify_artifact_raw(src)[0]
    req = dict(
        family_id="JRA",
        race_id=L.RACE,
        prediction_cutoff=L.CUTOFF,
        runners=build_source_runner_stubs(src),
    )
    # Force corpus discovery to a fresh empty directory, even in a complete checkout.
    with (
        TemporaryDirectory() as directory,
        patch(
            "jra_pedigree_corpus.build_corpus",
            side_effect=lambda root, **kw: (
                build_corpus(directory, **kw)
                if synthetic_population is None
                else synthetic_population(**kw)
            ),
        ),
        redirect_stdout(StringIO()),
        redirect_stderr(StringIO()),
    ):
        q = attach_source_features_to_request(req, src, L.M)
    full = L.full(q["runners"])
    rows = full["runners"]
    features = {
        row["runner_id"]: {k: v["category"] for k, v in row["evidence_features"].items()} for row in rows
    }
    measured = {
        r["runner_id"]: [k for k in L.idx.BASE if r["canonical_components"][k]["components"]]
        for r in rows
    }
    request = L.static(full, src)
    request["source_snapshot"] = src
    krs = build_krs_input(request)
    inputs = krs["krs_input_data"] if "krs_input_data" in krs else krs
    external = None
    if len(rows) >= 3:
        compiled = L.compile_features(request, src, L.POLICY)
        external = compiled["aki_evidence_features"]["external_state"]["category"]
    return dict(
        ready=src["formal_ready"],
        errors=src["errors"],
        keys=len(src["sources"]),
        features=features,
        observed=measured,
        scores={r["runner_id"]: L.values(r) for r in rows},
        trace_complete=full["index_provenance_replay"]["trace_complete_runner_count"],
        rank=request["static_prediction"]["ranking"],
        external=external,
        hsv={str(x["horse_no"]): x["hsv"] for x in inputs["horses"]},
    )


def contrast(a, b):
    def changes(field):
        return sorted(
            {
                k
                for rid, x in a[field].items()
                if rid in b[field]
                for k in set(x) | set(b[field][rid])
                if x.get(k) != b[field][rid].get(k)
            }
        )

    return dict(
        ready=b["ready"],
        errors=b["errors"],
        changed_features=changes("features"),
        changed_indices=changes("scores"),
        changed_hsv=changes("hsv"),
        rank=b["rank"],
        external=b["external"],
    )


def run():
    b = sample()
    base = compile_bundle(b)
    deltas = {}
    for kind in [*b["records"], "AV", "NO_MATCH_IDS"]:
        other = deepcopy(b)
        if kind == "AV":
            other["records"]["AV"] = f.ent([f.av(3)])
        elif kind == "NO_MATCH_IDS":
            other.pop("keibabook_final_workouts")
        else:
            other["records"].pop(kind)
        try:
            deltas[kind] = contrast(base, compile_bundle(other))
        except t.J.JravanSourceError as e:
            deltas[kind] = dict(rejected=str(e))
    return dict(base=base, interventions=deltas)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, ensure_ascii=False, sort_keys=True))
