"""JRA Revision 2 full re-prediction from the T-10 official re-observation, RECORD ONLY.

Owner 2026-11-28 15:48「10分前に直前再予想すべきでは」→「完全な再予想を作り、まず記録（推奨）」.
Production effect NONE: Revision 1 (the signed FINAL) stays the only delivered and settled version.
Nothing here is signed, delivered, or read by Production Role, MEC, Capital or Delivery.

For every race whose T-12..T-0 official re-observation was frozen by jra_rev2_shadow.observe
(runtime/jra_rev2_shadow/<date>/obs/<race_id>.json, observed before post):

  1. Take Revision 1's signed SOURCE artifact (runtime/executions/<race_id>-LIVE-R1/SOURCE) and replace
     only the official market / body-weight facts with the T-10 observation:
       * jra_official_race_card_detail.runners[]: win_odds, popularity_rank, current_body_weight,
         current_body_weight_change (the facts the evidence compiler reads);
       * jra_official_market_observation.runners[]: win_odds, popularity_rank;
       * aki_external_observations: odds drift = first → second T-12..T-0 point (Production's two-point
         rule). The series' first timestamp and first going stay bound to the Rev1 primary snapshot, so its
         interval_seconds is not the real gap and a going change since Rev1 counts as HIGH. The real gap is
         recorded as external_basis (record only; the registered arm is not redefined);
       * race going from the T-10 card when it changed;
     prediction_cutoff / source_freeze_at move to the observation time. Every other fact is Revision 1's.
  2. Run the Production code path unchanged: prepare_production_numerical (SOURCE→features→Base→
     Full20) → compile_static_owner (ZAI→Static→AKI→Role) → build_mec_plan (MEC→tickets).
  3. The same path is run once on the unmodified Revision-1 SOURCE (parity control): its ranking must
     equal the signed FINAL's, otherwise the race is recorded as PARITY_FAILED and excluded.

Inputs are pre-post observations only, so this may run after post (computed_at is recorded and the
result is never read). A withdrawal in the T-10 card is handled by jra_rev2_shadow v1 (Rev1 minus
withdrawn); the full re-prediction records WITHDRAWAL_V1_ONLY for that race.

  python runtime/analysis/jra_rev2_recompute.py run 2026-12-06 [--race RID]
  python runtime/analysis/jra_rev2_recompute.py audit 2026-12-06
"""
from __future__ import annotations

import argparse
import copy
import datetime as dt
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for p in ("runtime", "runtime/jra_source_runtime", "runtime/analysis"):
    if str(ROOT / p) not in sys.path:
        sys.path.insert(0, str(ROOT / p))
OUT = ROOT / "runtime/jra_rev2_shadow"
PROFILE = "KM-JRA-REV2-FULL-RECOMPUTE-v1"
DETAIL_FIELDS = ("win_odds", "popularity_rank", "current_body_weight", "current_body_weight_change")
ACTIVE = (None, "", "ACTIVE", "出走")


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def sha(o):
    return hashlib.sha256(json.dumps(o, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _t(x):
    return dt.datetime.fromisoformat(str(x).replace("Z", "+00:00"))


def source_envelope(race_id, root=ROOT):
    base = root / f"runtime/executions/{race_id}-LIVE-R1/SOURCE"
    lat = _j(base / "LATEST.json") or {}
    if lat.get("run_id"):
        env = _j(base / "runs" / str(lat["run_id"]) / "source_receipt_envelope.json")
        if env:
            return env
    runs = sorted((base / "runs").glob("*/source_receipt_envelope.json")) if (base / "runs").is_dir() else []
    return _j(runs[-1]) if runs else None


def withdrawn(obs):
    return sorted(r["horse_no"] for r in obs.get("runners") or [] if r.get("status") not in ACTIVE)


def patch_source(env, obs, snaps):
    """Revision-1 SOURCE with the T-10 official card in place of the Rev1 card facts, using Production code.

    * primary detail: win_odds / popularity_rank / current_body_weight / change from the first T-10 point,
      bound to that point's snapshot (the Rev1 primary snapshot entry is replaced by it);
    * market observation rebuilt by jra_market_observation.build_market_observation;
    * AKI two-point series rebuilt by attach_aki_external_observations (first → second T-10 point, the
      Rev1 re-observation snapshot is replaced by the second point);
    * current environment (going / weather) re-bound by bind_latest_environment from the second point's raw.
    Every other fact (history, pedigree, people, packs, same-day results) is Revision 1's.
    """
    from jra_market_observation import (attach_aki_external_observations, enrich_with_market_observation,
                                        sha_obj, EXTERNAL_TARGET_INTERVAL_SECONDS, EXTERNAL_CUTOFF_MARGIN_SECONDS)
    from jra_current_environment import bind_latest_environment
    env = copy.deepcopy(env)
    art = env["artifact"]
    (da, sa), (db, sb) = (snaps["first"]["detail"], snaps["first"]["snap"]), (snaps["second"]["detail"], snaps["second"]["snap"])
    if sa.get("snapshot_sha256") != obs.get("first_snapshot_sha256") or sb.get("snapshot_sha256") != obs.get("snapshot_sha256"):
        raise ValueError("REV2_SNAPSHOT_BINDING_MISMATCH")
    detail = art["jra_official_race_card_detail"]
    # The T-12 page is a re-observation snapshot (source_id ...-REOBSERVATION), so it cannot stand as the
    # signed primary-detail snapshot. The primary binding stays on Rev1's primary snapshot; only the facts
    # (odds / popularity / body weight) are replaced by the T-12 values, and the T-12 SHA is recorded.
    p1 = next((x for x in art.get("sources") or [] if x.get("source_id") == "JRA-OFFICIAL-RACE-CARD-DETAIL"
               and x.get("snapshot_sha256") == detail.get("source_snapshot_sha256")), None)
    if not p1:
        raise ValueError("REV2_REV1_PRIMARY_SNAPSHOT_MISSING")
    t1, t2 = _t(p1["fetched_at"]), _t(sb["fetched_at"])
    cutoff = max(t2 + dt.timedelta(seconds=1),
                 t1 + dt.timedelta(seconds=EXTERNAL_TARGET_INTERVAL_SECONDS + EXTERNAL_CUTOFF_MARGIN_SECONDS + 1)).isoformat()
    new = {str(r.get("horse_no")): r for r in da.get("runners") or [] if r.get("horse_no") is not None}
    if {str(r.get("horse_no")) for r in detail.get("runners") or []} != set(new):
        raise ValueError("REV2_RUNNER_SET_CHANGED")
    changes = {}
    for r in detail["runners"]:
        n = new[str(r["horse_no"])]
        for k in DETAIL_FIELDS:
            if n.get(k) != r.get(k):
                changes.setdefault(str(r["horse_no"]), {})[k] = {"rev1": r.get(k), "t10": n.get(k)}
            r[k] = n.get(k)
    detail["rev2_t12_snapshot_sha256"] = sa.get("snapshot_sha256")
    detail["sha256"] = sha_obj({k: v for k, v in detail.items() if k != "sha256"})
    art["jra_official_race_card_detail_sha256"] = sha_obj(detail)
    art["sources"] = [x for x in art.get("sources") or [] if x.get("source_id") != "JRA-OFFICIAL-RACE-CARD-DETAIL-REOBSERVATION"]
    enrich_with_market_observation(art)
    attach_aki_external_observations(art, cutoff, refetch=lambda: (db, sb), sleep=lambda s: None,
                                     now=lambda: t1 + dt.timedelta(seconds=EXTERNAL_TARGET_INTERVAL_SECONDS))
    if (art.get("aki_external_observation_status") or {}).get("status") != "PASS":
        raise ValueError("REV2_AKI_SERIES_FAILED:" + str((art.get("aki_external_observation_status") or {}).get("reason")))
    art["prediction_cutoff"] = cutoff
    art["source_freeze_at"] = cutoff
    before = (art.get("jra_race_context") or {}).get("going")
    art = bind_latest_environment(art, cutoff)
    after = (art.get("jra_race_context") or {}).get("going")
    if before != after:
        changes["_going"] = {"rev1": before, "t10": after}
    art["source_snapshot_sha256"] = sha({k: v for k, v in art.items() if k != "source_snapshot_sha256"})
    env["artifact"] = art
    return env, cutoff, changes


class _FrozenClock:
    """Research shim: the Production bridge stamps the Static Owner with now(); a re-prediction computed
    after post must carry its declared freeze basis (the Rev2 cutoff) instead. Never a LIVE computation."""

    def __init__(self, module, at):
        self.module, self.at, self.orig = module, _t(at), None

    def __enter__(self):
        orig = self.orig = self.module.datetime
        at = self.at

        class _D(orig):  # type: ignore[misc, valid-type]
            @classmethod
            def now(cls, tz=None):
                return at.astimezone(tz) if tz else at.replace(tzinfo=None)
        self.module.datetime = _D
        return self

    def __exit__(self, *exc):
        self.module.datetime = self.orig


def static_and_tickets(intent, env, final, frozen_at):
    """Production path up to PRE_KRS (prepare → Static Owner → handoff incl. AKI v2.1 → Formal request) + MEC."""
    import jra_execution_maturity_bridge as B
    from jra_production_auto_handoff import compile_production_auto_handoff
    from minimum_efficient_coverage import build_mec_plan
    orig = intent.get("execution_id") or (intent["race_id"] + "-LIVE-R1")
    q = dict(intent, execution_id=orig + "-REV2-RESEARCH", prediction_id=orig + "-REV2-RESEARCH",
             original_pre_race_execution_id=orig)
    with _FrozenClock(B, frozen_at):
        report = B.prepare_production_numerical(q, env, source_execution_id=orig)
        req = compile_production_auto_handoff(q, env, report, current_authority=B.load_current_authority(),
                                              frozen_at=frozen_at)
        try:
            req = B.build_formal_request(req, env, source_execution_id=orig)
        except Exception as e:  # noqa: BLE001 - the MEC input is the handoff request either way
            req["_formal_request_error"] = f"{type(e).__name__}:{str(e)[:160]}"
    sp = req.get("static_prediction") or {}
    from minimum_efficient_coverage import _active_roles
    roles = _active_roles(req)
    out = {"ranking": [str(x) for x in sp.get("ranking") or []],
           "active_columns": {c: sorted((h for h, r in roles.items() if c in r), key=lambda x: int(x) if x.isdigit() else x)
                              for c in ("W", "P2", "P3")},
           "aki_action": (req.get("aki_information_gate") or {}).get("action"),
           "formal_request_error": req.get("_formal_request_error")}
    try:
        mec = build_mec_plan(req)
        out["tickets"] = mec["tickets"]
        out["investment"] = mec["minimum_required_capital"]
    except Exception as e:  # noqa: BLE001 - an MEC refusal (e.g. AKI no-bet) is itself the result
        out["tickets"], out["investment"], out["mec_refused"] = [], 0, f"{type(e).__name__}:{str(e)[:200]}"
    return out


def _ticket_keys(tickets):
    return sorted((str(t.get("bet_type")), tuple(str(x) for x in t.get("selection") or [])) for t in tickets or [])


def external_basis(obs, changes):
    """What the recomputed AKI external_state really compared (evidence only)."""
    first = obs.get("first_observed_at")
    return {"odds": "FIRST_TO_SECOND_T12_POINT",
            "odds_gap_seconds": round((_t(obs["observed_at"]) - _t(first)).total_seconds(), 3) if first else None,
            "going": "REV1_TO_SECOND_T12_POINT", "going_changed_since_rev1": "_going" in changes}


def recompute(race_id, date, now=None, root=ROOT):
    now = now or dt.datetime.now(dt.timezone.utc)
    obs = _j(OUT / date / "obs" / f"{race_id}.json")
    final = _j(root / f"runtime/final_artifacts/{race_id}.json")
    intent = _j(root / f"runtime/jra_formal_intents/{race_id}-LIVE-R1.json")
    env = source_envelope(race_id, root)
    rec = {"profile": PROFILE, "race_id": race_id, "record_only": True, "production_effect": "NONE",
           "computed_at": now.isoformat(timespec="seconds"), "rev1_final_sha256": (final or {}).get("sha256"),
           "observation_sha256": (obs or {}).get("sha256"), "observed_at": (obs or {}).get("observed_at"),
           "post": (obs or {}).get("post")}
    if not obs or obs.get("status") != "OBSERVED":
        rec["status"] = "NO_T10_OBSERVATION"
    elif not (final and intent and env):
        rec["status"] = "REV1_INPUT_MISSING"
    elif _t(obs["observed_at"]) >= _t(obs["post"]):
        rec["status"] = "OBSERVATION_AFTER_POST_EXCLUDED"
    elif withdrawn(obs):
        rec.update(status="WITHDRAWAL_V1_ONLY", withdrawn=withdrawn(obs))
    elif (final.get("final_ticket") or {}).get("no_bet"):
        rec["status"] = "REV1_NO_BET"
    else:
        try:
            base = static_and_tickets(intent, env, final, intent["prediction_cutoff"])
            fr = [str(x) for x in (final.get("final_prediction_package") or {}).get("ranking") or []]
            rec["parity"] = {"ranking_equal": base["ranking"] == fr,
                             "tickets_equal": _ticket_keys(base["tickets"]) == _ticket_keys((final.get("final_ticket") or {}).get("tickets")),
                             "replay_ranking": base["ranking"], "final_ranking": fr,
                             "mec_replay_investment": base["investment"],
                             "rev1_investment": (final.get("final_ticket") or {}).get("total_investment")}
            if base["ranking"] != fr:
                rec["status"] = "PARITY_FAILED"
            else:
                snaps = _j(OUT / date / "obs" / f"{race_id}.snap.json")
                if not snaps:
                    raise ValueError("REV2_SNAPSHOTS_MISSING")
                env2, cutoff, changes = patch_source(env, obs, snaps)
                it2 = dict(intent, prediction_cutoff=cutoff, external_dispatch_deadline_at=cutoff)
                rev2 = static_and_tickets(it2, env2, final, cutoff)
                rec["external_basis"] = external_basis(obs, changes)
                rec.update(status="RECOMPUTED", rev2_cutoff=cutoff, changes=changes, rev1_mec_replay=base, rev2=rev2,
                           rev2_source_snapshot_sha256=env2["artifact"]["source_snapshot_sha256"])
        except Exception as e:  # noqa: BLE001 - record only
            rec.update(status="RECOMPUTE_ERROR", error=f"{type(e).__name__}:{str(e)[:300]}")
    rec["sha256"] = sha(rec)
    return rec


def run(date, race=None, root=ROOT):
    done = []
    for p in sorted((OUT / date / "obs").glob("KM-JRA-*.json")):
        rid = p.stem
        if "." in rid or (race and rid != race):  # .snap / .first side files
            continue
        dst = OUT / date / "full" / f"{rid}.json"
        if dst.exists():
            continue
        rec = recompute(rid, date, root=root)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n")
        done.append({"race_id": rid, "status": rec["status"]})
    return done


def _band(x, edges, labels):
    if x is None:
        return "不明"
    for e, lab in zip(edges, labels):
        if x < e:
            return lab
    return labels[-1]


def drift(rec):
    ch = rec.get("changes") or {}
    odds = [abs(v["win_odds"]["t10"] / v["win_odds"]["rev1"] - 1) for v in ch.values()
            if isinstance(v, dict) and "win_odds" in v and v["win_odds"]["rev1"]]
    bw = [abs((v["current_body_weight"]["t10"] or 0) - (v["current_body_weight"]["rev1"] or 0)) for v in ch.values()
          if isinstance(v, dict) and "current_body_weight" in v and v["current_body_weight"]["rev1"] is not None]
    mo, mb = (max(odds) if odds else 0.0), (max(bw) if bw else 0)
    return {"max_odds_rel_change": round(mo, 4), "max_body_weight_change_vs_rev1": mb,
            "odds_band": _band(mo, (0.1, 0.3), ("<10%", "10-30%", "30%+")),
            "body_weight_band": _band(mb, (1, 6), ("0kg", "1-5kg", "6kg+"))}


def _settle(final, tickets, official, investment=None):
    from jra_production_postresult import settle_final
    f = copy.deepcopy(final)
    f["final_ticket"]["tickets"] = tickets
    if investment is not None:  # the arm's own MEC total, not Revision 1's
        f["final_ticket"]["total_investment"] = investment
    s = settle_final(f, official)
    return {k: s.get(k) for k in ("total_investment", "total_payout", "refund", "profit_loss", "pfs")}


def audit(date, root=ROOT):
    rows = []
    for p in sorted((OUT / date / "full").glob("KM-JRA-*.json")):
        rec = _j(p)
        row = {"race_id": rec["race_id"], "status": rec["status"]}
        if rec["status"] == "RECOMPUTED":
            r1, r2 = rec["rev1_mec_replay"], rec["rev2"]
            w1 = set((r1.get("active_columns") or {}).get("W") or [])
            w2 = set((r2.get("active_columns") or {}).get("W") or [])
            key = lambda t: (t.get("bet_type"), tuple(str(x) for x in t.get("selection") or []))  # noqa: E731
            k1, k2 = {key(t) for t in r1["tickets"]}, {key(t) for t in r2["tickets"]}
            row["parity_tickets_equal"] = (rec.get("parity") or {}).get("tickets_equal")
            row.update(drift(rec), ranking_changed=r1["ranking"] != r2["ranking"],
                       w_in=sorted(w2 - w1), w_out=sorted(w1 - w2),
                       tickets_added=len(k2 - k1), tickets_removed=len(k1 - k2))
            res = _j(root / f"runtime/results/{rec['race_id']}.json") or {}
            off = res.get("official_result") or {}
            final = _j(root / f"runtime/final_artifacts/{rec['race_id']}.json")
            if off.get("top3") and final:
                win = str(off["top3"][0])
                row.update(winner=win,
                           winner_rank_rev1=r1["ranking"].index(win) + 1 if win in r1["ranking"] else None,
                           winner_rank_rev2=r2["ranking"].index(win) + 1 if win in r2["ranking"] else None,
                           winner_in_w_rev1=win in w1, winner_in_w_rev2=win in w2)
                try:
                    row["settle_rev1_mec_replay"] = _settle(final, r1["tickets"], off, r1.get("investment")) if r1["tickets"] else None
                    row["settle_rev2"] = _settle(final, r2["tickets"], off, r2.get("investment")) if r2["tickets"] else None
                except Exception as e:  # noqa: BLE001 - audit only
                    row["settle_error"] = str(e)[:200]
        rows.append(row)
    rc = [r for r in rows if r["status"] == "RECOMPUTED"]
    summ = {"races": len(rows), "recomputed": len(rc), "ranking_changed": sum(r["ranking_changed"] for r in rc),
            "w_changed": sum(bool(r["w_in"] or r["w_out"]) for r in rc),
            "tickets_changed": sum(bool(r["tickets_added"] or r["tickets_removed"]) for r in rc)}
    for arm in ("settle_rev1_mec_replay", "settle_rev2"):
        s = [r[arm] for r in rc if r.get(arm) and r.get("parity_tickets_equal")]
        inv, pay = sum(x["total_investment"] or 0 for x in s), sum(x["total_payout"] or 0 for x in s)
        summ[arm] = {"races": len(s), "investment": inv, "payout": pay, "pfs": round(100 * pay / inv, 1) if inv else None}
    out = {"profile": PROFILE + "-AUDIT", "race_date": date, "record_only": True, "summary": summ, "races": rows}
    (OUT / date).mkdir(parents=True, exist_ok=True)
    (OUT / date / "full_audit.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    return out


def selftest(race_id, out_dir, root=ROOT):
    """Known past race, no new facts. Rev1's own two official pages stand in for the T-10 pair:
    (a) identical -> Rev2 must reproduce Rev1; (b) perturbed first-point market / body weight."""
    global OUT
    import base64
    import gzip
    from jra_race_card_detail import parse_race_card_detail
    env = source_envelope(race_id, root)
    final = _j(root / f"runtime/final_artifacts/{race_id}.json")
    art = env["artifact"]
    d = art["jra_official_race_card_detail"]
    sa = next(x for x in art["sources"] if x.get("source_id") == "JRA-OFFICIAL-RACE-CARD-DETAIL"
              and x.get("snapshot_sha256") == d.get("source_snapshot_sha256"))
    sb = next(x for x in art["sources"] if x.get("source_id") == "JRA-OFFICIAL-RACE-CARD-DETAIL-REOBSERVATION")
    db = parse_race_card_detail(gzip.decompress(base64.b64decode(sb["raw_gzip_b64"])), sb.get("content_type", ""))
    db["source_snapshot_sha256"] = sb["snapshot_sha256"]
    rank = [str(x) for x in final["final_prediction_package"]["ranking"]]
    pert = copy.deepcopy(d)
    by = {str(r["horse_no"]): r for r in pert["runners"]}
    top, nxt = by[rank[0]], by[rank[1]]
    top.update(win_odds=round((top["win_odds"] or 2) * 2.5, 1), current_body_weight=(top["current_body_weight"] or 480) - 14,
               current_body_weight_change=-14)
    nxt.update(win_odds=round(max(1.1, (nxt["win_odds"] or 5) * 0.5), 1))
    for i, r in enumerate(sorted(pert["runners"], key=lambda r: r["win_odds"] or 999), 1):
        r["popularity_rank"] = i
    saved, OUT = OUT, Path(out_dir)
    res = {}
    try:
        for name, da in (("identical", d), ("perturbed", pert)):
            o = {"status": "OBSERVED", "observed_at": sb["fetched_at"], "first_observed_at": sa["fetched_at"],
                 "post": final["scheduled_post_at"], "snapshot_sha256": sb["snapshot_sha256"],
                 "first_snapshot_sha256": sa["snapshot_sha256"], "going": None,
                 "runners": [{"horse_no": r["horse_no"], **{k: r.get(k) for k in DETAIL_FIELDS}, "status": "ACTIVE"}
                             for r in da["runners"]]}
            o["sha256"] = sha(o)
            od = OUT / name / "obs"
            od.mkdir(parents=True, exist_ok=True)
            (od / f"{race_id}.json").write_text(json.dumps(o, ensure_ascii=False))
            (od / f"{race_id}.snap.json").write_text(json.dumps(
                {"first": {"detail": da, "snap": sa}, "second": {"detail": db, "snap": sb}}, ensure_ascii=False))
            rec = recompute(race_id, name, root=root)
            r1, r2 = rec.get("rev1_mec_replay") or {}, rec.get("rev2") or {}
            res[name] = {"status": rec["status"], "error": rec.get("error"), "parity": rec.get("parity"),
                         "changes": rec.get("changes"),
                         "rev1_ranking": r1.get("ranking"), "rev2_ranking": r2.get("ranking"),
                         "rev1_W": (r1.get("active_columns") or {}).get("W"), "rev2_W": (r2.get("active_columns") or {}).get("W"),
                         "rev2_tickets": len(r2.get("tickets") or []), "rev2_investment": r2.get("investment"),
                         "rev2_mec_refused": r2.get("mec_refused"),
                         "rev2_equals_rev1_tickets": _ticket_keys(r2.get("tickets")) == _ticket_keys(r1.get("tickets"))}
    finally:
        OUT = saved
    return res


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run"); r.add_argument("date"); r.add_argument("--race")
    a = sub.add_parser("audit"); a.add_argument("date")
    t = sub.add_parser("selftest"); t.add_argument("race_id"); t.add_argument("--out", default="runtime_out/rev2_selftest")
    x = ap.parse_args()
    if x.cmd == "selftest":
        print(json.dumps(selftest(x.race_id, x.out), ensure_ascii=False, indent=1))
    elif x.cmd == "run":
        print(json.dumps(run(x.date, x.race), ensure_ascii=False))
    else:
        print(json.dumps(audit(x.date)["summary"], ensure_ascii=False))


if __name__ == "__main__":
    main()
