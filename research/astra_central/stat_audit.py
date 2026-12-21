"""Astra's synthetic comparison-coverage and temporal controls for STATMODEL.

No model from disk. No real features, odds, payout, git history or forward event.
The locally generated result stays in a private temporary directory or in memory.
"""

from copy import deepcopy
from datetime import datetime, timedelta
from itertools import permutations
from pathlib import Path
from math import isfinite
from collections import Counter
from tempfile import TemporaryDirectory
from unittest.mock import patch
import json

import lab as L
from analysis import jra_stat_model_shadow as sm
import jra_multi_primary_shadow as mp
import readback_audit as rb


def model():
    """A fictional coefficient vector chosen to exercise the existing branches."""
    n = len(sm.feature_names([]))
    m = dict(
        venues=[],
        version="SYNTHETIC",
        A=dict(coef=[0.2] + [0.0] * (n - 1)),
        scale=[1.0] * n,
        STATIC=dict(gamma=0.70),
        B=dict(beta_A=0.8, beta_M=0.6),
        discount={k: dict(lambda2=1.0, lambda3=1.0) for k in ("A", "B")},
        train_last_date="20981229",
        created_at="2098-12-31T15:00:00+09:00",
    )
    m["sha256"] = sm._sha(m)
    return m


def synthetic_official(at):
    """Independent input-shape control; never relabel a source object."""
    return dict(
        synthetic_only=True,
        race=dict(surface="芝", distance=1200),
        source_snapshot=dict(
            jra_official_market_observation=dict(
                official=True,
                captured_at=at,
                provider="SYNTHETIC-CONTROL",
                status="PASS",
                runners=[dict(runner_id=str(i), win_odds=10 * i) for i in range(1, 4)],
            )
        ),
    )


def market_notes(observation, ids, cutoff):
    """A list of reasons for audit. It cannot change preregistration or permit comparisons."""
    if not observation:
        return ["OBSERVATION_MISSING"]
    r = set()
    if observation.get("status") != "PASS":
        r.add("OBSERVATION_NOT_PASS")
    if observation.get("official") is not True:
        r.add("OFFICIAL_REQUIRED_BY_STATMODEL")
    try:
        stamp = datetime.fromisoformat(observation["captured_at"])
        edge = datetime.fromisoformat(cutoff)
        if not all(x.utcoffset() is not None for x in (stamp, edge)):
            r.add("TIME_UNKNOWN")
        elif stamp > edge:
            r.add("AFTER_CUTOFF")
    except (TypeError, ValueError, KeyError):
        r.add("TIME_UNKNOWN")
    rows = observation.get("runners") or []
    nos = [str(x.get("runner_id")) for x in rows]
    if len(set(nos)) != len(nos):
        r.add("DUPLICATED_ID")
    if set(nos) != set(ids):
        r.add("RECONCILE_ACTIVE_SET")
    if any(
        type(x.get("win_odds")) not in (int, float) or not isfinite(x["win_odds"]) or x["win_odds"] <= 0
        for x in rows
    ):
        r.add("ODDS_NOT_COMPLETE")
    return sorted(r)


def comparison(final, request):
    """Exercise the documented input filename through a guarded memory reader."""
    now = sm._ts("2099-01-01T15:05:00+09:00")
    assert sm.model_usable(model(), "20990101", now)
    assert now < sm._ts(final["scheduled_post_at"]) - sm.FREEZE_MARGIN
    ids = tuple(final["final_prediction_package"]["index_provenance_replay"]["runners"])
    rid = final["race_id"]
    source = request.get("source_snapshot", {})
    observation = source.get("jra_official_market_observation") or {}
    prior = sm._sha(request)

    def read(p):
        name = Path(p).relative_to(sm.ROOT).as_posix()
        if name == f"runtime/requests/{rid}-LIVE-R1-FORMAL.json":
            return request
        if name == f"runtime/final_artifacts/{rid}.json":
            return final
        raise AssertionError(name)

    with patch.object(sm, "_j", side_effect=read):
        race = sm.load_prerace(final)
        rec = sm.build(final, {"TEST": model()}, now)
        v = rec["versions"]["TEST"]
        counts = Counter()
        for order in permutations(ids):
            res = dict(order=list(order), non_starters=[])
            row = sm.evaluate_record(rec, "TEST", res, None)
            counts["orders"] += 1
            counts["joint_metrics"] += sm.agg_probs([row])["races"]
    assert prior == sm._sha(request)
    return dict(
        status=rec["status"],
        market_status=race["market_status"],
        observation_status=observation.get("status"),
        official=observation.get("official"),
        fact_authority=observation.get("production_fact_authority"),
        notes=market_notes(observation, ids, final["prediction_cutoff"]),
        budget=rec["budget"],
        models=sorted(k for k, x in v["win_probability"].items() if x),
        arms={k: x["status"] for k, x in v["arms"].items()},
        counts=dict(counts),
        primary=sm.PRIMARY_ARM in v["arms"],
        production_effect=rec["production_effect"],
        synthetic_only=True,
        forward_admission=False,
    )


def coverage():
    controls = {}
    for active in (True, False):
        files, *_ = rb.generate(rb.origin(active), split=True)
        q = files[rb.REQUEST]
        final = files[rb.FINAL]
        controls["jravan" if active else "no_o1"] = comparison(final, q)
        if active:
            for name, at in (("official", "14:50:00"), ("late", "15:00:01")):
                r = synthetic_official("2099-01-01T" + at + "+09:00")
                controls[name] = comparison(final, r)
    return controls


def prereg():
    obj = json.loads((L.ROOT / sm.PREREG).read_text())
    assert obj["first_eligible_race_date"].replace("-", "") == sm.FIRST_ELIGIBLE
    assert "1分前より前" in obj["eligibility"][0]
    assert "main" in obj["eligibility"][1]
    return obj


def conflicts(record, *, added_at, entry_at=None):
    """Check the registration's stricter time boundary. Never grant admission."""
    reasons = set()
    try:
        d8 = sm._date_of(record["race_id"])
        frozen = datetime.fromisoformat(record["frozen_at"])
        post = datetime.fromisoformat(record["post"])
        if not all(v.utcoffset() is not None for v in (frozen, post)):
            raise ValueError
        if d8 != post.astimezone(sm.JST).strftime("%Y%m%d"):
            reasons.add("RACE_DAY_UNBOUND")
        if not d8 or d8 < sm.FIRST_ELIGIBLE:
            reasons.add("BEFORE_STATMODEL_START")
        if frozen >= post - sm.FREEZE_MARGIN:
            reasons.add("OUTSIDE_FREEZE_MARGIN")
        if added_at is None:
            reasons.add("NO_GIT_WITNESS")
        elif added_at >= post:
            reasons.add("GIT_NOT_BEFORE_POST")
        if entry_at is None:
            reasons.add("MAIN_ENTRY_UNKNOWN")
        elif frozen <= entry_at:
            reasons.add("PREREG_NOT_YET_ON_MAIN")
    except (TypeError, AttributeError, KeyError, ValueError):
        reasons.add("CLOCK_UNKNOWN")
    if record.get("sha256") != sm._sha({k: v for k, v in record.items() if k != "sha256"}):
        reasons.add("RECORD_DIGEST")
    return sorted(reasons)


def timing():
    """Exercise summary in an empty directory, with an explicit fake first-add clock."""
    prereg()
    samples = [
        ("too_early", "20261204", 120, 110),
        ("control", "20261205", 61, 59),
        ("edge", "20261205", 60, 55),
        ("late", "20261205", 59, 50),
        ("no_git", "20261205", 100, None),
        ("post_git", "20261205", 100, 0),
        ("past_post", "20261205", 0, 0),
        ("bad_hash", "20261205", 120, 90),
    ]
    results = {}
    clock = {}
    with TemporaryDirectory(prefix="astra-synthetic-") as tmp:
        root = Path(tmp)
        rr = root / "runtime/results"
        rr.mkdir(parents=True)
        for index, (case, date, delta, git) in enumerate(samples, 1):
            rid = f"KM-JRA-ZZZ-{date}-R{index:02d}"
            post = datetime.strptime(date, "%Y%m%d").replace(hour=15, tzinfo=sm.JST)
            frozen = post - timedelta(seconds=delta)
            loc = root / "runtime/jra_stat_model_shadow" / post.date().isoformat()
            loc.mkdir(parents=True, exist_ok=True)
            # All versions and inputs are deliberately synthetic.
            scores = {"1": 0.5, "2": 0.3, "3": 0.2}
            v = dict(version="FICTION", win_probability={k: scores for k in sm.PROB_MODELS})
            record = dict(
                race_id=rid,
                post=post.isoformat(),
                frozen_at=frozen.isoformat(),
                status="FROZEN",
                versions=dict(REGISTERED=v),
                production_effect="NONE",
                synthetic_only=True,
            )
            record["sha256"] = "0" * 64 if case == "bad_hash" else sm._sha(record)
            (loc / (rid + ".json")).write_text(json.dumps(record))
            (rr / (rid + ".json")).write_text(json.dumps(dict(official_result=dict(top3=[1, 2, 3]))))
            clock[rid] = post - timedelta(seconds=git) if git is not None else None
            results[case] = dict(
                identifier=rid,
                notes=conflicts(record, added_at=clock[rid]),
                writer_margin_met=frozen < post - sm.FREEZE_MARGIN,
            )
        with patch.object(mp, "_git_added_at", side_effect=lambda p: clock[p.stem]) as git:
            report = sm.summary(root)
        assert git.call_count == len(samples)
        ids = {row["race_id"] for row in report["forward_races"]["REGISTERED"]}
        for row in results.values():
            row["legacy_counted"] = row.pop("identifier") in ids
    return dict(
        samples=results,
        mp_first=mp.FIRST_ELIGIBLE,
        stat_first=sm.FIRST_ELIGIBLE,
        number_counted=len(ids),
        true_forward=0,
    )


def outcome_notes(p, res):
    """Report issues before scoring without changing the frozen prediction universe."""
    ids = list(p)
    gone = set(res["non_starters"])
    top = res["order"][:3]
    problems = []
    if len(top) != 3 or len(set(top)) != 3 or set(top) - set(ids) or set(top) & gone:
        problems.append("TOP_THREE_UNBOUND")
    if not gone <= set(ids):
        problems.append("WITHDRAWAL_ID_UNKNOWN")
    if (
        any(type(v) not in (int, float) or not isfinite(v) or v < 0 for v in p.values())
        or not 0.9999 <= sum(p.values()) <= 1.0001
    ):
        problems.append("SCORE_VECTOR_INVALID")
    if problems:
        return dict(problems=problems)
    active = {h: v for h, v in p.items() if h not in gone}
    if not sum(active.values()):
        return dict(problems=["NO_ACTIVE_MASS"])
    ranked = lambda m: sorted(m, key=lambda h: (-m[h], int(h) if h.isdigit() else 0))

    def rank(m):
        return dict(
            winner_rank=ranked(m).index(top[0]) + 1, top3_in_top5=len(set(top) & set(ranked(m)[:5]))
        )

    return dict(problems=[], frozen=rank(p), active=rank(active), split_for_withdrawal=bool(gone))


def scoring_controls():
    p = {str(i): v for i, v in enumerate([0.36, 0.24, 0.15, 0.1, 0.09, 0.06], 1)}
    cases = {}
    for key, order, gone in [
        ("active", ["2", "3", "6"], []),
        ("withdrawn", ["2", "3", "6"], ["1"]),
        ("unlisted_winner", ["8", "2", "3"], []),
        ("duplicated", ["2", "2", "3"], []),
    ]:
        res = dict(order=order, non_starters=gone)
        prior = deepcopy(p)
        result = sm.prob_metrics(p, res)
        notes = outcome_notes(p, res)
        assert p == prior
        cases[key] = dict(
            legacy={k: result[k] for k in ["winner_rank", "top3_in_top5", "winner_logloss"]},
            diagnostic=notes,
        )
    return cases


def run():
    return dict(synthetic_only=True, comparison=coverage(), time=timing(), scores=scoring_controls())


def calendar_inventory(labels, first_day, last_day, observation_time):
    """Compare dated labels to an inclusive interval without touching the real archive.

    Retain missing/ambiguous timestamps as a separate class. An in-window
    identifier does not certify the signature, settlement or model eligibility.
    """

    def day(raw):
        if not isinstance(raw, str) or len(raw) != 8 or not raw.isascii() or not raw.isdigit():
            raise ValueError("STAT_DAY_FORMAT")
        return datetime.strptime(raw, "%Y%m%d").date()

    lo, hi = day(first_day), day(last_day)
    if hi < lo or not isinstance(observation_time, datetime) or observation_time.utcoffset() is None:
        raise ValueError("STAT_TIME_RANGE")
    out = Counter()
    counts = Counter(label for label, _ in labels)
    for label, at in labels:
        if counts[label] > 1:
            out["duplicate"] += 1
            continue
        try:
            when = day(sm._date_of(label))
        except (TypeError, ValueError):
            out["invalid_id"] += 1
            continue
        if not lo <= when <= hi:
            out["outside"] += 1
            continue
        try:
            captured = sm._ts(at)
        except (ValueError, TypeError):
            out["capture_unknown"] += 1
            continue
        if captured > observation_time:
            out["future"] += 1
            continue
        if captured.astimezone(sm.JST).date() < when:
            out["capture_precedes_day"] += 1
            continue
        out["within_time_window"] += 1
    return dict(counts=dict(out), eligibility_granted=False)
