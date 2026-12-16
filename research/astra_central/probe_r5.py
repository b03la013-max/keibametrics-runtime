"""Run in an isolated checkout with PR #747's public adapter and synthetic tests."""

import itertools
import json
import test_source_candidate as t


def run():
    J, f = t.J, t.f
    if J.ADAPTER_REVISION != "R5":
        raise ValueError("Use #747 at e9874de0a2d5cdf93194df43a5e3e6d4701321e4")
    results = {}
    for k, person in (("KS", "jockey"), ("CH", "trainer")):
        for pattern in ((1, 2, 3), (1, 2, 2), (1, 2, 9), (1, 1, 2)):
            rows = [t.master(k, "20990101" if n == 9 else "20981231", n) for n in pattern]
            counts, selected = set(), set()
            for order in itertools.permutations(rows):
                a = J.build_artifact(t.race(**{k: f.ent(order)}), t.CUTOFF)
                assert J.verify_artifact_raw(a)[0]
                counts.add(a["jravan_provenance"]["person_master_same_made_conflicts"])
                selected.add(
                    a["jra_official_person_stats"]["runners"]["1"][person]["current_year_flat"]["wins"]
                )
            assert len(selected) == 1
            results[k + str(pattern)] = dict(selected=sorted(selected), counts=sorted(counts))
    for k in ("AV", "KS", "CH"):
        b = (
            t.race(AV=f.ent([f.av(2, "01011501")]))
            if k == "AV"
            else t.race(**{k: f.ent([t.master(k, "20990101")])})
        )
        if k != "AV":
            b["collected_at"] = "2098-12-31T23:59:59+09:00"
        a = J.build_artifact(b, t.CUTOFF)
        results[k] = dict(ready=a["formal_ready"], replayed=J.verify_artifact_raw(a)[0])
    return results


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
