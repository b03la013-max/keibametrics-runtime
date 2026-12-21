"""Exercise the same artificial starter events in isolated public adapter snapshots."""

import json
import test_source_candidate as t


def run():
    J, f = t.J, t.f
    results = {}
    for n in range(8):
        row = f.se(2, "2095100002")
        row = row[:331] + str(n).encode("ascii") + row[332:]
        # Use helpers that exist in both the R3 and R4 artificial suites.
        ks = f.rec(
            "KS",
            4173,
            {
                3: "1",
                4: "20981231",
                12: "01001",
                42: "テスト騎手",
                1016: "2099",
                1060: "000002",
                1066: "000010",
            },
        )
        b = f.bundle(
            KS=f.ent([ks]), CH=f.ent([t.master("CH")]), UM=f.ent([t.pedigree(i) for i in (1, 2, 3)])
        )
        b["records"]["SE"][1] = f.ent([row])[0]
        try:
            artifact = J.build_artifact(b, t.CUTOFF)
        except J.JravanSourceError as exc:
            results[n] = str(exc)
            continue
        assert artifact["formal_ready"] and J.verify_artifact_raw(artifact)[0]
        ids = {x["runner_id"] for x in artifact["official_runner_universe"]["runners"]}
        results[n] = "ACTIVE" if "2" in ids else "SCRATCHED"
    return dict(revision=J.ADAPTER_REVISION, events=results)


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
