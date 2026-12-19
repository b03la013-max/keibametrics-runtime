"""Write deterministic summaries of the synthetic audit to a new directory.

Run from a public-code-only snapshot. No historical race files or live services required.
"""

from pathlib import Path
import argparse
import json
import hashlib
import sys
import os

ROOT = Path(__file__).resolve().parents[2]


def guard(event, args):
    if event in {
        "socket.connect",
        "socket.getaddrinfo",
        "socket.sendto",
        "subprocess.Popen",
        "os.system",
    }:
        raise RuntimeError("External operation not allowed in the synthetic audit")


def run(dst):
    if not __debug__:
        raise RuntimeError("Assertions are required")
    dst = dst.resolve()
    if dst == ROOT or dst.is_relative_to(ROOT / "runtime"):
        raise ValueError("Use a separate output directory")
    dst.mkdir(parents=True, exist_ok=False)
    sys.addaudithook(guard)
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["MKL_NUM_THREADS"] = "1"
    sys.path.insert(0, str(ROOT / "runtime"))
    sys.path.insert(0, str(ROOT / "tests"))
    import authority_audit
    import flow
    import bridge
    import pedigree_control
    import context_audit
    import aki_audit
    import math_audit
    import workout_parity
    import quality_audit
    import conditional_audit
    import joint_audit
    import stat_audit
    import order_audit
    import convergence
    import ticket_audit
    import coverage_controls
    import settlement_audit
    import chain
    import stage_audit
    import manifest_audit
    import cohort_audit
    import tie_audit
    import readback_audit
    import runner_semantics
    import holdout

    hashes = {}

    def save(name, value):
        blob = (
            json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"
        ).encode()
        path = dst / (name + ".json")
        path.write_bytes(blob)
        hashes[path.name] = hashlib.sha256(blob).hexdigest()
        print(name, hashes[path.name], flush=True)

    save("authority", authority_audit.run())
    save("flow", flow.run())
    rich = flow.sample()
    missing_um = flow.sample()
    del missing_um["records"]["UM"]
    results = {}
    for key, b in [("rich", rich), ("sparse", flow.t.race()), ("missing_um", missing_um)]:
        record = bridge.run(b)
        if record.get("gate"):
            record["gate"].pop("source_snapshot_sha256", None)
        results[key] = record
    save("bridge", results)
    save("pedigree", pedigree_control.run())
    save("context", context_audit.run())
    save("aki", aki_audit.run())
    save("math", math_audit.assess())
    save("convergence", convergence.run())
    save("workout", workout_parity.run())
    save("quality", quality_audit.run())
    save("conditional", conditional_audit.run())
    save("settlement", settlement_audit.run())
    save("chain", chain.run())
    save("stage", stage_audit.run())
    save("manifest", manifest_audit.run())
    save("readback", readback_audit.run())
    save("cohort", cohort_audit.run())
    save("ties", tie_audit.run())
    save("propagation", aki_audit.boundary_controls())
    save("semantics", runner_semantics.run())
    save("joint", joint_audit.run())
    save("stat", stat_audit.run())
    save("order", order_audit.run())
    runs = {}
    controls = {}
    for kind in ("uniform", "grouped"):
        runs[kind] = ticket_audit.simulate(grouped=kind == "grouped")
        controls[kind] = coverage_controls.simulate(grouped=kind == "grouped")
        a = runs[kind]["counts"]
        b = controls[kind]["counts"]
        assert a["new_hit_orders"] == b["covered"]
        assert a["lost_orders"] == b["orders_lost_vs_old"]
        assert a["gained_orders"] == b["orders_gained_vs_old"]
        assert a["applied"] == b["applied"]
    save("tickets", runs)
    save("bounds", controls)
    initial, extension = holdout.audit()
    save("replication", initial)
    save("holdout", extension)
    (dst / "SHA256SUMS").write_text("".join(f"{v}  {k}\n" for k, v in sorted(hashes.items())))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    run(parser.parse_args().output)
