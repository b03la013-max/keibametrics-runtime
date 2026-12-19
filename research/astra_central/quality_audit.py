"""Synthetic omission and identity controls. Results contain counts and diagnostics, no raw rows."""

from collections import Counter
from math import isfinite
import json

import lab as L
import flow
import bridge
from oos_audit import active_market
from source_candidate import preflight

J, f = flow.t.J, flow.f


def coverage(bundle, artifact, *, history_counts=None, declared=None):
    """Check independent counts if provided. Counts alone never certify observation quality."""
    issues = set()
    unknown = set()

    def rows(kind):
        return J.decode_records(bundle["records"].get(kind), kind)

    card = artifact["jra_official_race_card_detail"]["runners"]
    active = [r for r in card if r["status"] == "ACTIVE"]
    ra = J.parse_ra(rows("RA")[0])
    if declared is None:
        unknown.add("DECLARED_REFERENCE")
    elif len(declared) != len(card) or set(declared) != {r["horse_id"] for r in card}:
        issues.add("DECLARED_REFERENCE")
    if ra["starters"] and ra["starters"] > len(card):
        issues.add("RA_STARTERS_EXCEED_CARD")
    if not ra["registered"] and not ra["starters"]:
        unknown.add("RA_FIELD_SIZE")

    expected = history_counts if history_counts is not None else {}
    for row in active:
        count = expected.get(row["horse_id"])
        if type(count) is not int or count < 0:
            unknown.add("HISTORY_COUNT:" + row["runner_id"])
        elif count != row["career_record"]["starts"]:
            issues.add("HISTORY_COUNT:" + row["runner_id"])
    context = {J.race_key(row) for row in rows("PAST_RA")}
    if any(J.race_key(x) not in context for x in rows("PAST_SE") if J.F(x, 3, 1) in J.RESULT_KUBUN):
        issues.add("PAST_CONTEXT_MISSING")

    prior = {}
    for row in rows("SD_SE"):
        prior.setdefault(J.race_key(row), []).append(J.parse_se(row))
    for row in rows("SD_RA"):
        race = J.parse_ra(row)
        se = prior.get(race["key"], [])
        if not se or any(x["data_kubun"] not in J.SAME_DAY_FINAL_KUBUN for x in se):
            continue
        if not race["starters"]:
            unknown.add("SD_STARTERS")
        elif len({x["horse_no"] for x in se if x["horse_no"]}) < race["starters"]:
            # Count supplied runner rows, not classified finishers. DNF can be legitimate.
            issues.add("SD_FEWER_ROWS_THAN_STARTERS")
        if not any(x["finish"] == 1 for x in se):
            issues.add("SD_NO_WINNER")

    market = artifact["jra_official_market_observation"]
    supplied = [
        x
        for x in market["runners"]
        if type(x.get("win_odds")) in (int, float) and isfinite(x["win_odds"]) and x["win_odds"] > 0
    ]
    ids = {r["runner_id"] for r in active}
    observed = {x["runner_id"] for x in supplied}
    if market["observed_runner_count"] != len(observed):
        issues.add("O1_DECLARED_AS_OBSERVED")
    if ids - observed:
        unknown.add("ACTIVE_ODDS_MISSING")
    try:
        active_market(artifact)
    except ValueError:
        from runner_semantics import grouped_market

        if grouped_market(active)["status"] == "TIED_OBSERVATION":
            unknown.add("STRICT_ORDER_NOT_IDENTIFIED_BY_TIED_RANKS")
        else:
            issues.add("ACTIVE_RANK_INCOMPLETE_OR_AMBIGUOUS")

    for row in rows("WH"):
        if J.race_key(row) != ra["key"]:
            continue
        for no, (v, sign, change) in J.parse_wh(row)["rows"].items():
            if str(no) not in ids:
                continue
            if v == 0 or (v is None and change is not None):
                issues.add("WH_WEIGHT_UNRESOLVED")
            if change and sign not in ("+", "-"):
                issues.add("WH_DELTA_SIGN_UNKNOWN")

    return dict(
        declared=len(card),
        active=len(ids),
        market_rows=market["runner_count"],
        market_reported_observed=market["observed_runner_count"],
        market_usable_odds=len(observed & ids),
        issues=sorted(issues),
        unknown=sorted(unknown),
        approval=False,
    )


def fixture(label):
    b = flow.sample()
    r = b["records"]
    x = b["keibabook_final_workouts"][0]

    def change(key, at, fields):
        rows = J.decode_records(r[key], key)
        rows[at] = flow.edit(rows[at], fields)
        r[key] = f.ent(rows)

    if label == "reference":
        pass
    elif label == "history_one_missing":
        r["PAST_SE"] = [s for i, s in enumerate(r["PAST_SE"]) if i % 3]
    elif label == "history_all_missing":
        del r["PAST_SE"]
    elif label == "same_day_top3_only":
        r["SD_SE"] = [s for i, s in enumerate(r["SD_SE"]) if i % 6 < 3]
    elif label == "same_day_winners_only":
        r["SD_SE"] = [s for i, s in enumerate(r["SD_SE"]) if i % 6 == 0]
    elif label == "declared_short":
        change("RA", 0, {884: "04"})
    elif label == "market_absent":
        del r["O1"]
    elif label == "market_two":
        r["O1"][-1] = f.ent([f.o1("01011445", {1: 2.1, 2: 4})])[0]
    elif label == "market_rank_duplicate":
        change("O1", -1, {58: "01"})
    elif label == "weight_absent_with_delta":
        change("WH", 0, {74: "   "})
    elif label == "weight_zero":
        change("WH", 0, {74: "000"})
    elif label == "weight_sign_unknown":
        change("WH", 0, {77: "?"})
    elif label in ("hc_unknown", "hc_miho"):
        change("HC", 0, {12: "0"})
        x.update(tresen="美" if label == "hc_miho" else "")
    elif label in ("hc_no_lap", "hc_sentinel"):
        change("HC", 0, {56: "000" if label == "hc_no_lap" else "999"})
        x.update(final1f=None)
    elif label == "hc_before_training_day":
        x.update(captured_at="2098-12-25T09:00:00+09:00")
    elif label == "hc_missing_id":
        x.update(source_id="")
    elif label == "hc_missing_hash":
        x.update(content_sha256="")
    else:
        raise ValueError("Unknown fixture")
    return b


def describe(label):
    b = fixture(label)
    expected = {f"209510000{i}": 5 for i in range(1, 4)}
    issue = None
    try:
        preflight(b, L.CUTOFF)
    except J.JravanSourceError as exc:
        issue = str(exc)
    i, e, r = bridge.prepare(b)
    src = e["artifact"]
    assert J.verify_artifact_raw(src)[0]
    q = r["prepared_numerical_request"]
    rows = q["runners"]
    calc = [L.values(x) for x in rows]
    result = dict(
        source_accepted=src["formal_ready"],
        count_check=coverage(b, src, history_counts=expected, declared=set(expected)),
        provider=src["provider"],
        preflight_flag=issue,
        first_feature_authorities=dict(
            Counter(v.get("source_authority") for v in rows[0]["evidence_features"].values())
        ),
        first_match=src["jra_registered_common"]["workout"]["runners"][0]["match_status"],
        first_profile=rows[0]["canonical_components"]["HPI"]["profile"],
        first_speed=rows[0]["evidence_features"].get("workout_speed", {}).get("category"),
        career_starts=[a["career_starts"] for a in rows],
        first_indices={k: calc[0][k] for k in ("TRI", "GCI", "BWI", "ZAI_WIN")},
        second_vmi=calc[1]["VMI"],
    )
    try:
        h = bridge.handoff(i, e, r)
    except ValueError as exc:
        return dict(result, stop=str(exc))
    return dict(
        result,
        rank=h["static_prediction"]["ranking"],
        columns=h["aki_column_selection"]["columns"],
        gate=h["aki_information_gate"]["action"],
    )


def run():
    return {
        label: describe(label)
        for label in (
            "reference",
            "history_one_missing",
            "history_all_missing",
            "same_day_top3_only",
            "same_day_winners_only",
            "declared_short",
            "market_absent",
            "market_two",
            "market_rank_duplicate",
            "weight_absent_with_delta",
            "weight_zero",
            "weight_sign_unknown",
            "hc_unknown",
            "hc_miho",
            "hc_no_lap",
            "hc_sentinel",
            "hc_before_training_day",
            "hc_missing_id",
            "hc_missing_hash",
        )
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
