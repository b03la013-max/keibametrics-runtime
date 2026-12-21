"""Offline comparison for fabricated JRAVAN bundles; cannot select the authoritative going."""

from datetime import datetime
import json
import flow
import bridge
from krs_prediction_utility import _request_static_roles


def compare(b):
    i, e, r = bridge.prepare(b)
    req = bridge.handoff(i, e, r)
    src = e["artifact"]
    context = src["jra_race_context"]
    surface = context["surface"]
    freeze = datetime.fromisoformat(src["source_freeze_at"])
    day = context["race_date"].replace("-", "")
    J = flow.t.J
    race = req["krs_input_data"]["race"]
    observations = src.get("aki_external_observations") or []
    latest = {}
    for row in J.decode_records(b["records"].get("WE"), "WE"):
        w = J.parse_we(row)
        if J.F(row, 12, 14) != J.race_key(J.decode_records(b["records"]["RA"], "RA")[0])[:14]:
            continue
        if w["announced"] == J.UNANNOUNCED or not w["now"].get(surface):
            continue
        t = J.announced_at(day, w["announced"])
        if t <= freeze:
            latest.setdefault(t, set()).add(w["now"][surface])
    values = latest[max(latest)] if latest else set()
    expected = next(iter(values)) if len(values) == 1 else None
    roles = _request_static_roles(req)
    horses = req["krs_input_data"]["horses"]
    return dict(
        going_from_RA=context["going"],
        going_from_WE_as_of_freeze=expected,
        last_WE_at=max(latest).isoformat() if latest else None,
        AKI_at_last_O1=observations[-1]["going"] if observations else None,
        last_O1_at=observations[-1]["observed_at"] if observations else None,
        KRS_input=race["going"],
        assessment="UNKNOWN"
        if not expected
        else ("CONSISTENT" if expected == race["going"] else "RECONCILE"),
        KRS_horses_with_static_roles=sum(bool(h["static_roles"]) for h in horses),
        measurement_horses_with_roles=sum(bool(v) for v in roles.values()),
        first_horse_static_w_aki=horses[0]["static"]["w_aki"],
        race_W_AKI=req["official_aki_package"]["components"]["W-AKI"]["value"],
    )


def run():
    stale = flow.sample()
    reverted = flow.sample()
    reverted["records"]["WE"] += flow.f.ent([flow.f.we("01011447", "1", "2")])
    unknown = flow.sample()
    del unknown["records"]["WE"]
    return dict(stale=compare(stale), later_update=compare(reverted), no_we=compare(unknown))


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, sort_keys=True, indent=2))
