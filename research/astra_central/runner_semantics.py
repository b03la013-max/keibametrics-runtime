"""Count synthetic pre-start events separately and keep reported ties as groups.

Diagnostic views only. No population estimate or authority to redefine an official start.
"""

from collections import defaultdict
from copy import deepcopy
import json
import lab as L
import flow
import bridge

J, f = flow.t.J, flow.f
BEFORE = {"1", "2", "3"}
POST = {"4", "5", "6", "7"}


def starts(bundle, reference=None):
    by_id = defaultdict(list)
    for row in J.decode_records(bundle["records"].get("PAST_SE"), "PAST_SE"):
        s = J.parse_se(row)
        if s["data_kubun"] in J.RESULT_KUBUN:
            by_id[s["horse_id"]].append(s)
    result = {}
    for row in J.decode_records(bundle["records"]["SE"], "SE"):
        sid = J.parse_se(row)["horse_id"]
        history = by_id[sid]
        markers = [r["abnormal"] for r in history]
        problems = []
        if len(set(x["key"] for x in history)) != len(history):
            problems.append("DUPLICATE")
        if any(m not in BEFORE | POST | {"", "0"} for m in markers):
            problems.append("UNKNOWN_MARKER")
        if any(x["abnormal"] in BEFORE and x["finish"] for x in history):
            problems.append("PRESTART_WITH_FINISH")
        n = sum(m not in BEFORE for m in markers)
        expected = (reference or {}).get(sid)
        if problems or type(expected) is not int or expected < 0:
            status = "UNKNOWN"
        elif n != expected:
            status = "CHECK_UNDERCOUNT" if n < expected else "CHECK_OVERCOUNT"
        else:
            status = "COUNTS_AGREE_ONLY"
        result[sid] = dict(
            final_rows=len(markers),
            prestart=sum(m in BEFORE for m in markers),
            poststart=sum(m in POST for m in markers),
            no_finish=sum(not r["finish"] for r in history),
            count_if_excluding_prestart=None if problems else n,
            comparison=status,
            issues=problems,
        )
    return result


def grouped_market(active):
    """Display identical odds/rank as a group, not as a fabricated unique order."""
    from math import isfinite

    if not active or len({r["runner_id"] for r in active}) != len(active):
        raise ValueError("INVALID_ACTIVE_SET")
    groups = defaultdict(list)
    for row in active:
        v = row.get("popularity_rank")
        if type(v) is not int or v < 1:
            return dict(status="INCOMPLETE", groups=[])
        groups[v].append(row)
    labels = []
    issues = set()
    rank_slot = 1
    for value, entries in sorted(groups.items()):
        labels.append(dict(rank=value, members=sorted(r["runner_id"] for r in entries)))
        if value != rank_slot:
            issues.add("NONSTANDARD_RANK_PATTERN")
        rank_slot += len(entries)
        odds = [r.get("win_odds") for r in entries]
        if not all(type(x) in (float, int) and isfinite(x) and x > 0 for x in odds):
            issues.add("MISSING_ODDS")
        elif len(set(odds)) > 1:
            issues.add("DIFFERENT_ODDS_IN_GROUP")
    status = (
        "RECONCILE"
        if issues
        else ("TIED_OBSERVATION" if len(labels) < len(active) else "ORDER_OBSERVED")
    )
    return dict(status=status, groups=labels, issues=sorted(issues))


def historical(event, other_starts):
    if not 0 <= other_starts <= 4:
        raise ValueError("OUTSIDE_SYNTHETIC_SCOPE")
    b = flow.sample()
    rows = J.decode_records(b["records"]["PAST_SE"], "PAST_SE")
    kept = [row for i, row in enumerate(rows) if i % 3 or i // 3 <= other_starts]
    if event is None:
        kept = kept[1:]
    else:
        kept[0] = flow.edit(
            kept[0],
            {332: event, 335: "00", 339: "0000", 352: "00000000", 364: "00", 391: "000", 532: "    "},
        )
    b["records"]["PAST_SE"] = f.ent(kept)
    return b


def materialize(b):
    i, e, r = bridge.prepare(b)
    a = e["artifact"]
    rows = r["prepared_numerical_request"]["runners"]
    values = [L.values(x) for x in rows]
    card = a["jra_official_race_card_detail"]["runners"]
    out = dict(
        career=card[0]["career_record"]["starts"],
        first_runs=[v["finish"] for v in card[0]["recent_runs"]],
        profile=rows[0]["canonical_components"]["HPI"]["profile"],
        zai=values[0]["ZAI_WIN"],
        vmi=values[1]["VMI"],
        market=grouped_market([x for x in card if x["status"] == "ACTIVE"]),
    )
    try:
        h = bridge.handoff(i, e, r)
    except ValueError as exc:
        out["stop"] = str(exc)
    else:
        out["rank"] = h["static_prediction"]["ranking"]
        out["head"] = h["aki_column_selection"]["columns"]["W"]
    return out


def run():
    history = {}
    for n in range(5):
        group = {}
        for event in [None, "1", "2", "3", "4"]:
            b = historical(event, n)
            test = deepcopy(b)
            summary = starts(test, {"2095100001": n + int(event == "4")})["2095100001"]
            state = materialize(test)
            assert test == b
            group[event or "absent"] = dict(input_status=summary, observed=state)
        history[str(n)] = group
    market = {}
    for label, price, rank in (
        ("baseline", 4, "02"),
        ("distinct_price_same_rank", 4, "01"),
        ("same_price_distinct_rank", 2.1, "02"),
        ("joint_tie", 2.1, "01"),
    ):
        b = flow.sample()
        row = f.o1("01011445", {1: 2.1, 2: price, 3: 9})
        b["records"]["O1"][-1] = f.ent([flow.edit(row, {58: rank})])[0]
        market[label] = materialize(b)
    return dict(history=history, market=market, synthetic_only=True, production_effect="NONE")


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2, sort_keys=True))
