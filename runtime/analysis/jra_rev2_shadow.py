"""JRA T-10 pre-post re-check (Revision 2), RECORD ONLY.

Owner approval 2026-11-21 10:19 (implementation from 11/26; record only from the 11/28 card).
Production effect NONE: Revision 1 (the signed FINAL) stays the only delivered and settled version.
Nothing here is delivered, signed as Production, or read by Role, MEC, Capital or Delivery.

At post-12..post-0 minutes, for every race with a signed FINAL (Revision 1), the JRA official
開催お知らせ (runtime/jra_official_daily/<date>.json, refreshed with force=True by the race-day loop
just before this check) is compared with Revision 1:
  * 出走取消 / 競走除外 of a Revision-1 runner  -> material; Revision 2 = Revision 1 minus the
    withdrawn runners (ranking, roles and tickets; JRA refunds tickets that contain them), budget
    not reallocated. This is the lightweight recompute; no MEC re-run, no KRS.
  * 騎手変更 / 発走時刻変更 -> recorded, not material (no index here reads them after FINAL).
  * body weight / odds at T-10 -> NOT OBSERVED by this version (needs an official odds / 馬体重
    reader; recorded as such so the audit never claims it).
Revision 1 is never modified. Output: runtime/jra_rev2_shadow/<date>/<race_id>.json (one per race,
written once, at the first check inside the window).

  python runtime/analysis/jra_rev2_shadow.py check 2026-11-28 [--now ISO]
  python runtime/analysis/jra_rev2_shadow.py audit 2026-11-28

v2 (Owner 2026-11-28 15:48「10分前に直前再予想すべきでは」→「完全な再予想を作り、まず記録」):
  * observe: inside T-12..T-0 the race-day loop re-fetches the official JRADB 出馬表 (単勝オッズ・人気・
    当日馬体重・増減・取消) twice per race (>= 80 s apart, the Production AKI two-point rule), with jra_race_card_detail.fetch_race_card_reobservation(cutoff=post),
    and freezes it with its snapshot SHA-256 under runtime/jra_rev2_shadow/<date>/obs/<race_id>.json.
    A fetch after post is refused by the snapshot gate; a failure is recorded and Revision 1 stands.
  * recompute (research workflow, may run after post because its only inputs are pre-post
    observations): see runtime/analysis/jra_rev2_recompute.py.
"""
from __future__ import annotations

import argparse
import copy
import datetime as dt
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "runtime"))
OUT = ROOT / "runtime/jra_rev2_shadow"
PROFILE = "KM-JRA-REV2-SHADOW-v1"
JST = dt.timezone(dt.timedelta(hours=9))
WINDOW_MIN = 12
NAME = {"札幌": "SPP", "函館": "HKD", "福島": "FKS", "新潟": "NGT", "東京": "TKY", "中山": "NKY",
        "中京": "CHK", "京都": "KYO", "阪神": "HSN", "小倉": "KKR"}
WITHDRAW = ("出走取消", "競走除外")


def _j(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _sha(o):
    return hashlib.sha256(json.dumps(o, ensure_ascii=False, sort_keys=True).encode()).hexdigest()


def schedule(date):
    st = _j(ROOT / f"runtime/jra_race_day_status/{date}.json") or {}
    races = st.get("races") or []
    races = races if isinstance(races, list) else list(races.values())
    return {r["race_id"]: r.get("post") for r in races if r.get("race_id") and r.get("post")}


NOTICE_MAX_AGE_SECONDS = 15 * 60


def meeting_label(race_id, meeting_key):
    """'0720260402' (venue 07 / 2026 / 4th meeting / day 2) + KM-JRA-CHK-... -> '4回中京2日', else None."""
    if not re.fullmatch(r"\d{10}", str(meeting_key or "")):
        return None
    name = next((k for k, v in NAME.items() if v == race_id.split("-")[2]), None)
    return f"{int(meeting_key[6:8])}回{name}{int(meeting_key[8:10])}日" if name else None


def notices_for(date, race_id, meeting_key=None, now=None):
    """(observed_at, [notice]) for this race from the LATEST official observation, or (None, None) = unknown.

    "No notice" ([]) is returned only when the latest observation itself carries the notices, lists this very
    meeting day and this very race. A failed latest fetch, a stale one (> 15 min before now), one stamped after now, another day of
    the same venue (the page lists yesterday and today side by side on consecutive days) or a missing race
    row is unknown, so check() retries inside the window instead of freezing an empty record.
    """
    doc = _j(ROOT / f"runtime/jra_official_daily/{date}.json") or {}
    last = (doc.get("observations") or [None])[-1]
    if not last or not last.get("notices"):
        return None, None
    seen = last.get("last_seen_at") or last.get("observed_at")
    if now is not None:
        try:
            age = (now - dt.datetime.fromisoformat(str(seen).replace("Z", "+00:00"))).total_seconds()
        except (ValueError, TypeError):
            return None, None
        if age < 0 or age > NOTICE_MAX_AGE_SECONDS:   # < 0: not yet observed at `now`
            return None, None
    venue, rno = race_id.split("-")[2], str(int(race_id.rsplit("-R", 1)[1]))
    label = meeting_label(race_id, meeting_key)
    hits = [m for m in last["notices"].get("meetings") or []
            if NAME.get(re.sub(r"^\d+回|\d+日$", "", m.get("meeting") or "")) == venue
            and (label is None or m.get("meeting") == label)]
    if len(hits) != 1 or (hits[0].get("races") or {}).get(rno) is None:
        return None, None
    return seen, list(hits[0]["races"][rno])


def build(race_id, final, observed_at, notices, now):
    fp = final.get("final_prediction_package") or {}
    ranking = [str(x) for x in fp.get("ranking") or []]
    roles = {str(k): list(v) for k, v in (fp.get("roles") or {}).items()}
    tickets = list((final.get("final_ticket") or {}).get("tickets") or [])
    withdrawn = sorted({int(n["horse_no"]) for n in notices or []
                        if n.get("type") in WITHDRAW and isinstance(n.get("horse_no"), int)
                        and str(n["horse_no"]) in ranking})
    other = [n for n in notices or [] if n.get("type") not in WITHDRAW]
    rec = {"profile": PROFILE, "race_id": race_id, "record_only": True, "production_effect": "NONE",
           "checked_at": now.isoformat(timespec="seconds"), "post": final.get("scheduled_post_at"),
           "rev1_final_sha256": final.get("sha256"), "rev1_frozen_at": (final.get("final_ticket") or {}).get("frozen_at"),
           "official_notices_observed_at": observed_at, "notices": notices,
           "withdrawn": withdrawn, "other_changes": other,
           "body_weight_odds": "NOT_OBSERVED_BY_V1",
           "material": bool(withdrawn)}
    if withdrawn:
        out = {str(x) for x in withdrawn}
        kept = [t for t in tickets if not out & {str(s) for s in t.get("selection") or []}]
        rec["rev2"] = {"method": "REV1_MINUS_WITHDRAWN_NO_REALLOCATION",
                       "ranking": [x for x in ranking if x not in out],
                       "roles": {k: v for k, v in roles.items() if k not in out},
                       "tickets": kept,
                       "removed_tickets": len(tickets) - len(kept),
                       "investment": sum(int(t.get("stake") or 0) for t in kept),
                       "rev1_investment": sum(int(t.get("stake") or 0) for t in tickets)}
    rec["sha256"] = _sha(rec)
    return rec


OBS_PROFILE = "KM-JRA-REV2-OBSERVATION-v1"
OBS_FIELDS = ("win_odds", "popularity_rank", "current_body_weight", "current_body_weight_change", "status")


def intent_for(race_id):
    return _j(ROOT / f"runtime/jra_formal_intents/{race_id}-LIVE-R1.json") or {}


def _default_fetch(cutoff, race_date, meeting_key, race_no):
    sys.path.insert(0, str(ROOT / "runtime/jra_source_runtime"))
    from jra_race_card_detail import fetch_race_card_reobservation
    return fetch_race_card_reobservation(cutoff, race_date=race_date, meeting_key=meeting_key, race_no=race_no)


SECOND_POINT_SECONDS = 80   # Production AKI two-point rule: >= 75 s between the two official observations


def _facts(detail):
    return sorted(({"horse_no": int(r["horse_no"]), **{k: r.get(k) for k in OBS_FIELDS}}
                   for r in detail.get("runners") or [] if r.get("horse_no") is not None), key=lambda x: x["horse_no"])


def observation_record(race_id, post, a, b, now):
    """a / b = (detail, snap) of the first (~T-12) and second (>= 80 s later) official observations."""
    (da, sa), (db, sb) = a, b
    rec = {"profile": OBS_PROFILE, "race_id": race_id, "record_only": True, "production_effect": "NONE",
           "status": "OBSERVED", "post": post, "attempted_at": now.isoformat(timespec="seconds"),
           "observed_at": sb.get("fetched_at"), "first_observed_at": sa.get("fetched_at"),
           "cutoff_relation": sb.get("cutoff_relation"),
           "snapshot_sha256": sb.get("snapshot_sha256"), "first_snapshot_sha256": sa.get("snapshot_sha256"),
           "going": (db.get("race_environment") or {}).get("going"),
           "runners": _facts(da), "second_runners": _facts(db)}
    rec["sha256"] = _sha(rec)
    return rec


def _fail(dst, rid, post, now, e, final_by):
    err = {"at": now.isoformat(timespec="seconds"), "error": f"{type(e).__name__}:{str(e)[:200]}"}
    with (dst.parent / f"{rid}.attempts.jsonl").open("a") as fh:
        fh.write(json.dumps(err, ensure_ascii=False) + "\n")
    if now >= final_by:
        rec = {"profile": OBS_PROFILE, "race_id": rid, "record_only": True, "production_effect": "NONE",
               "status": "FETCH_FAILED", "post": post, "last_error": err, "revision_in_force": "REV1"}
        rec["sha256"] = _sha(rec)
        dst.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n")
        return {"race_id": rid, "status": "FETCH_FAILED"}
    return None


def observe(date, now=None, fetch=None):
    """T-12..T-0 official re-observation (two points, >= 80 s apart, like Production's AKI pair) per race
    with a signed FINAL. The first point is kept in obs/<race_id>.first.json until the second is taken;
    the final record obs/<race_id>.json and the raw snapshots obs/<race_id>.snap.json are written once.
    Failures go to obs/<race_id>.attempts.jsonl; nothing by post-2 minutes -> FETCH_FAILED (Rev1 stands).
    """
    now = now or dt.datetime.now(JST)
    fetch = fetch or _default_fetch
    done = []
    for rid, post in sorted(schedule(date).items()):
        try:
            p = dt.datetime.fromisoformat(post.replace("Z", "+00:00"))
        except ValueError:
            continue
        if not (p - dt.timedelta(minutes=WINDOW_MIN) <= now < p):
            continue
        od = OUT / date / "obs"
        dst = od / f"{rid}.json"
        if dst.exists() or not _j(ROOT / f"runtime/final_artifacts/{rid}.json"):
            continue
        od.mkdir(parents=True, exist_ok=True)
        first_p = od / f"{rid}.first.json"
        first = _j(first_p)
        final_by = p - dt.timedelta(minutes=2)
        it = intent_for(rid)
        mk = (it.get("jra_source") or {}).get("jra_meeting_key")
        if first:
            t1 = dt.datetime.fromisoformat(first["snap"]["fetched_at"].replace("Z", "+00:00"))
            if now < t1 + dt.timedelta(seconds=SECOND_POINT_SECONDS):
                continue
        try:
            if not mk or not it.get("race_no"):
                raise ValueError("REV2_OBS_INTENT_MEETING_KEY_MISSING")
            detail, snap = fetch(p.isoformat(), it.get("race_date") or date, mk, int(it["race_no"]))
            if snap.get("cutoff_relation") == "POST_CUTOFF":
                raise ValueError("REV2_OBS_POST_CUTOFF")
        except Exception as e:  # noqa: BLE001 - observation only; Revision 1 stands
            r = _fail(dst, rid, post, now, e, final_by)
            if r:
                done.append(r)
            continue
        if not first:
            first_p.write_text(json.dumps({"detail": detail, "snap": snap}, ensure_ascii=False) + "\n")
            continue
        rec = observation_record(rid, post, (first["detail"], first["snap"]), (detail, snap), now)
        (od / f"{rid}.snap.json").write_text(json.dumps({"first": first, "second": {"detail": detail, "snap": snap}},
                                                         ensure_ascii=False) + "\n")
        dst.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n")
        first_p.unlink()
        done.append({"race_id": rid, "status": "OBSERVED"})
    return done


def check(date, now=None):
    now = now or dt.datetime.now(JST)
    done = []
    for rid, post in sorted(schedule(date).items()):
        try:
            p = dt.datetime.fromisoformat(post.replace("Z", "+00:00"))
        except ValueError:
            continue
        if not (p - dt.timedelta(minutes=WINDOW_MIN) <= now < p):
            continue
        dst = OUT / date / f"{rid}.json"
        final = _j(ROOT / f"runtime/final_artifacts/{rid}.json")
        if dst.exists() or not final or (final.get("final_ticket") or {}).get("no_bet"):
            continue
        key = (intent_for(rid).get("jra_source") or {}).get("jra_meeting_key")
        observed_at, notices = notices_for(date, rid, key, now)
        if observed_at is None:
            continue  # no usable official observation yet; the next loop iteration retries inside the window
        rec = build(rid, final, observed_at, notices, now)
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(json.dumps(rec, ensure_ascii=False, indent=1) + "\n")
        done.append({"race_id": rid, "material": rec["material"]})
    return done


def _settle(final, tickets, official):
    from jra_production_postresult import settle_final
    f = copy.deepcopy(final)
    f["final_ticket"]["tickets"] = tickets
    s = settle_final(f, official)
    return {k: s.get(k) for k in ("total_investment", "total_payout", "refund", "profit_loss", "pfs")}


def audit(date):
    rows = []
    for p in sorted((OUT / date).glob("KM-JRA-*.json")):
        rec = _j(p)
        res = _j(ROOT / f"runtime/results/{rec['race_id']}.json")
        final = _j(ROOT / f"runtime/final_artifacts/{rec['race_id']}.json")
        row = {"race_id": rec["race_id"], "material": rec["material"], "withdrawn": rec["withdrawn"]}
        if res and final and (res.get("official_result") or {}).get("top3"):
            off = res["official_result"]
            win = str(off["top3"][0])
            r1 = [str(x) for x in (final.get("final_prediction_package") or {}).get("ranking") or []]
            r2 = (rec.get("rev2") or {}).get("ranking") or r1
            roles1 = (final.get("final_prediction_package") or {}).get("roles") or {}
            roles2 = (rec.get("rev2") or {}).get("roles") or roles1
            row.update(winner=win, winner_rank_rev1=r1.index(win) + 1 if win in r1 else None,
                       winner_rank_rev2=r2.index(win) + 1 if win in r2 else None,
                       winner_in_w_rev1="W" in (roles1.get(win) or []), winner_in_w_rev2="W" in (roles2.get(win) or []))
            try:
                row["settle_rev1"] = _settle(final, (final.get("final_ticket") or {}).get("tickets") or [], off)
                if rec.get("rev2"):
                    row["settle_rev2"] = _settle(final, rec["rev2"]["tickets"], off)
            except Exception as e:  # noqa: BLE001 - audit only
                row["settle_error"] = str(e)[:200]
        rows.append(row)
    out = {"profile": PROFILE + "-AUDIT", "race_date": date, "record_only": True, "races": rows,
           "summary": {"checked": len(rows), "material": sum(r["material"] for r in rows)}}
    (OUT / date).mkdir(parents=True, exist_ok=True)
    (OUT / date / "audit.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    return out


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check"); c.add_argument("date"); c.add_argument("--now")
    o = sub.add_parser("observe"); o.add_argument("date"); o.add_argument("--now")
    a = sub.add_parser("audit"); a.add_argument("date")
    x = ap.parse_args()
    if x.cmd == "observe":
        print(json.dumps(observe(x.date, dt.datetime.fromisoformat(x.now) if x.now else None), ensure_ascii=False))
    elif x.cmd == "check":
        print(json.dumps(check(x.date, dt.datetime.fromisoformat(x.now) if x.now else None), ensure_ascii=False))
    else:
        print(json.dumps(audit(x.date)["summary"], ensure_ascii=False))


if __name__ == "__main__":
    main()
