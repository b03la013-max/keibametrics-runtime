"""JRA graded-stakes EARLY PREVIEW (枠順確定版 / 前日版) — RECORD ONLY, REFERENCE ONLY.

Owner 2026-12-08 14:37「重賞のみ事前に検討したいので早めに買い目を出すことはできますか？枠順が決まった日の金曜日予想とか」
→ 14:4x「枠順確定後＋前日の夜（推奨）」.

Production effect NONE. An early preview is never signed, delivered as a FINAL, settled, or counted in the
official record; Revision 1 (built from T-55) stays the only Production prediction. Nothing here writes to
runtime/executions, runtime/final_artifacts, runtime/jra_formal_intents or the delivery ledger.

Scope: JRA flat graded races only (G1 / G2 / G3 on the official JRADB card; jump races excluded).

Stages
  frame : 枠順確定版. The official 出馬表 (frame / horse numbers) is out: Saturday races on Thursday night,
          Sunday races on Friday night (race_date - 2 days, 21:43 JST nominal).
  eve   : 前日版. The night before (race_date - 1 day, 21:43 JST nominal); 前日発売 odds are used if the
          official card shows them.

Computation (same path as runtime/analysis/jra_rev2_recompute.static_and_tickets):
  SOURCE → features → Base → ZAI → Static → AKI → Role → MEC → tickets via prepare_production_numerical →
  compile_production_auto_handoff → build_formal_request → build_mec_plan, under the research frozen clock.

SOURCE
  LIVE         : the official JRA card fetched now with the existing Production acquisition function
                 (jra_source_runtime/app.source_acquire, ephemeral research key — the Railway / Production
                 source runtime is not touched), plus the BB / KB / TSL band pack in
                 runtime/jra_supplemental_packs/<race_id>.json if one already exists, filtered to sources
                 available before the stage time. This needs the official JRA site, so it runs in GitHub
                 Actions (km-jra-early-preview.yml); from a cloud session `run` dispatches that workflow.
  PAST_REPLAY  : test on a past graded race. Revision 1's signed SOURCE with every race-day fact removed
                 (odds, popularity, body weight, going / weather, AKI two-point, same-day results, JMA
                 weather) and the pack filtered to sources available before the stage time.
  A fact that is not available is recorded as missing. Nothing is filled in.

Outputs: runtime/jra_early_preview/<race_date>/<race_id>.<stage>.json and presentation.md;
         <race_id>.diff.json once Revision 1's FINAL exists (rank / W / ticket differences).

  python3 runtime/analysis/jra_early_preview.py run --date 2026-12-13 --stage frame
  python3 runtime/analysis/jra_early_preview.py replay --date 2026-12-06 --stage frame
  python3 runtime/analysis/jra_early_preview.py compare --date 2026-12-06
"""
from __future__ import annotations

import argparse
import base64
import copy
import datetime as dt
import gzip
import hashlib
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
for p in ("runtime", "runtime/jra_source_runtime", "runtime/analysis"):
    if str(ROOT / p) not in sys.path:
        sys.path.insert(0, str(ROOT / p))

PROFILE = "KM-JRA-EARLY-PREVIEW-v1"
OUT_REL = "runtime/jra_early_preview"
JST = dt.timezone(dt.timedelta(hours=9))
STAGES = {"frame": {"label": "枠順確定版", "days_before": 2},
          "eve": {"label": "前日版", "days_before": 1}}
STAGE_HOUR_JST, STAGE_MINUTE_JST = 21, 43  # the scheduled delivery task fires 21:43 JST (Thu/Fri/Sat)
GRADE_ANY_RE = re.compile(r"icon_grade_(jg1|jg2|jg3|g1|g2|g3)\.png")
GRADE_LABEL = {"g1": "GⅠ", "g2": "GⅡ", "g3": "GⅢ"}
PROTECTED_PREFIXES = ("runtime/executions/", "runtime/final_artifacts/", "runtime/jra_formal_intents/",
                      "runtime/jra_delivery", "runtime/results/", "runtime/performance_ledger/")
DAY_OF_DETAIL_FIELDS = ("win_odds", "popularity_rank", "current_body_weight", "current_body_weight_change")
WORKFLOW = "km-jra-early-preview.yml"
REPO = "b03la013-max/keibametrics-runtime"
FOOTER = "正式の買い目は当日発走前に出ます"
NOTICE = ("参考・早期版：記録のみ（production_effect NONE）。署名なし・精算なし・正式成績に数えません。"
          "確率は未較正のため EV・Kelly は算出しません。")


class EarlyPreviewError(ValueError):
    pass


def _j(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def sha(o):
    return hashlib.sha256(json.dumps(o, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def _t(x):
    return dt.datetime.fromisoformat(str(x).replace("Z", "+00:00"))


def out_dir(race_date, root=ROOT):
    return Path(root) / OUT_REL / race_date


def _assert_research_path(path, root=ROOT):
    rel = Path(path).resolve().relative_to(Path(root).resolve()).as_posix()
    if not rel.startswith(OUT_REL + "/") or any(rel.startswith(x) for x in PROTECTED_PREFIXES):
        raise EarlyPreviewError("EARLY_PREVIEW_WRITE_OUTSIDE_RESEARCH_DIR:" + rel)
    return rel


def _write(path, obj, root=ROOT):
    _assert_research_path(path, root)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    text = obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False, indent=1) + "\n"
    Path(path).write_text(text, encoding="utf-8")


def stage_time(race_date, stage):
    """Nominal stage time (JST 21:43, race_date - N days)."""
    if stage not in STAGES:
        raise EarlyPreviewError("STAGE_UNKNOWN:" + str(stage))
    d = dt.date.fromisoformat(race_date) - dt.timedelta(days=STAGES[stage]["days_before"])
    return dt.datetime(d.year, d.month, d.day, STAGE_HOUR_JST, STAGE_MINUTE_JST, tzinfo=JST)


# ---------------------------------------------------------------- grade (scope)

def grade_from_card_html(html):
    """Grade of the TARGET race from the official JRADB detailed card (race_name span icon).

    Returns 'g1' / 'g2' / 'g3', or None for an ungraded race. A jump grade (jg*) is out of scope (None).
    """
    if not html:
        return None
    i = html.find('class="race_name"')
    if i < 0:
        return None
    seg = html[i:i + 600]
    end = seg.find("</h2>")
    seg = seg if end < 0 else seg[:end]
    m = GRADE_ANY_RE.search(seg)
    if not m or m.group(1).startswith("j"):
        return None
    return m.group(1)


def _raw_html(snap):
    raw = gzip.decompress(base64.b64decode(snap["raw_gzip_b64"]))
    ct = str(snap.get("content_type") or "")
    enc = "utf-8" if "utf-8" in ct.lower() else "shift_jis"
    return raw.decode(enc, "ignore")


def grade_from_source(art):
    d = art.get("jra_official_race_card_detail") or {}
    for s in art.get("sources") or []:
        if (s.get("source_id") == "JRA-OFFICIAL-RACE-CARD-DETAIL" and s.get("raw_gzip_b64")
                and s.get("snapshot_sha256") == d.get("source_snapshot_sha256")):
            return grade_from_card_html(_raw_html(s))
    return None


def race_name_from_source(art):
    ctx = art.get("jra_race_context") or (art.get("jra_official_race_card_detail") or {}).get("race_context") or {}
    raw = str(ctx.get("raw_race_context") or "")
    m = re.search(r"第\d+回\s*(\S+)", raw)
    return m.group(1) if m else None


def require_graded(grade):
    if grade not in GRADE_LABEL:
        raise EarlyPreviewError("EARLY_PREVIEW_SCOPE_GRADED_ONLY")


# ---------------------------------------------------------------- facts available at the stage

def _drop(art, *keys):
    for k in keys:
        art.pop(k, None)
        art.pop(k + "_sha256", None)


def strip_day_of_facts(art):
    """Remove every race-day fact from a SOURCE artifact (PAST_REPLAY). Missing stays missing."""
    from jra_market_observation import sha_obj
    art = copy.deepcopy(art)
    removed = []
    d = art.get("jra_official_race_card_detail") or {}
    for r in d.get("runners") or []:
        for k in DAY_OF_DETAIL_FIELDS:
            if r.get(k) is not None:
                removed.append(k)
            r[k] = None
    for ctx in (d.get("race_environment"), d.get("race_context"), art.get("jra_race_context")):
        if isinstance(ctx, dict):
            for k in ("going", "weather", "going_surface"):
                if k in ctx and ctx[k] is not None:
                    removed.append("going_weather")
                    ctx[k] = None
    if d:
        d["sha256"] = sha_obj({k: v for k, v in d.items() if k != "sha256"})
        art["jra_official_race_card_detail_sha256"] = sha_obj(d)
    if art.get("jra_race_context"):
        art["jra_race_context_sha256"] = sha_obj(art["jra_race_context"])
    # Body weight is printed on race day only; the runner universes carry it too.
    for key in ("jra_official_runner_universe", "official_runner_universe", "jra_declared_runner_universe"):
        u = art.get(key)
        if isinstance(u, dict) and u.get("runners"):
            for r in u["runners"]:
                for k in ("body_weight", "body_weight_change"):
                    if r.get(k) is not None:
                        removed.append("runner_universe_body_weight")
                    if k in r:
                        r[k] = None
            u["runner_universe_sha256"] = sha_obj({k: v for k, v in u.items() if k != "runner_universe_sha256"})
            if key + "_sha256" in art:
                art[key + "_sha256"] = sha_obj(u) if key != "official_runner_universe" else u["runner_universe_sha256"]
    # The retained race-day page (odds, body weight, going) is not used: the parsed race-day-free view stands.
    for s in art.get("sources") or []:
        if s.get("source_id") == "JRA-OFFICIAL-RACE-CARD-DETAIL" and s.pop("raw_gzip_b64", None) is not None:
            s["early_preview_raw_withheld"] = "RACE_DAY_PAGE_NOT_AVAILABLE_AT_STAGE"
            removed.append("race_day_card_raw")
    for key in ("jra_official_market_observation", "aki_external_observations", "jra_official_same_day_results",
                "jma_weather_evidence", "jra_current_environment_binding", "jra_current_environment_reconciliation"):
        if art.get(key) is not None:
            removed.append(key)
        _drop(art, key)
    art["aki_external_observation_status"] = {"status": "MISSING", "reason": "EARLY_PREVIEW_BEFORE_RACE_DAY"}
    art["sources"] = [s for s in art.get("sources") or []
                      if not str(s.get("source_id") or "").startswith("JRA-SAME-DAY-")
                      and s.get("source_id") != "JRA-OFFICIAL-RACE-CARD-DETAIL-REOBSERVATION"]
    try:  # rebuilt from the stripped facts (no same-day bias, no body weight)
        from jra_auxiliary_evidence import enrich_with_auxiliary_evidence
        art = enrich_with_auxiliary_evidence(art)
    except Exception:  # noqa: BLE001 - auxiliary evidence has no Production authority
        _drop(art, "jra_auxiliary_evidence")
    art["early_preview_removed_day_of_facts"] = sorted(set(removed))
    art["source_snapshot_sha256"] = sha({k: v for k, v in art.items() if k != "source_snapshot_sha256"})
    return art


def filter_pack(pack, at, *, replay):
    """Keep only the band-pack sources available (and, for LIVE, ingested) at the stage time.

    A feature survives only if every evidence_ref names a kept source. Returns (pack | None, report)."""
    from jra_supplemental_evidence_pack import _sha as pack_sha
    if not isinstance(pack, dict) or not pack.get("sources"):
        return None, {"status": "NO_PACK", "kept": [], "dropped": []}
    kept, dropped = [], []
    for s in pack["sources"]:
        times = [s.get("available_at")] + ([] if replay else [s.get("ingested_at")])
        ok = all(x and _t(x) <= at for x in times)
        (kept if ok else dropped).append(s)
    report = {"kept": [s["source_id"] for s in kept], "dropped": [s["source_id"] for s in dropped]}
    if not kept:
        return None, dict(report, status="NO_SOURCE_AVAILABLE_AT_STAGE")
    ids = {"SUPP:" + s["source_id"] for s in kept}
    rf = {}
    for h, feats in (pack.get("runner_features") or {}).items():
        keep = {k: v for k, v in (feats or {}).items()
                if isinstance(v, dict) and v.get("evidence_refs") and set(v["evidence_refs"]) <= ids}
        if keep:
            rf[h] = keep
    if not rf:
        return None, dict(report, status="NO_FEATURE_AVAILABLE_AT_STAGE")
    out = {k: copy.deepcopy(v) for k, v in pack.items() if k != "pack_sha256"}
    out["sources"] = copy.deepcopy(kept)
    out["runner_features"] = rf
    if dropped or replay:
        out["captured_at"] = max(s["available_at"] for s in kept)
        out["early_preview_filtered"] = {"stage_time": at.isoformat(), "dropped_sources": report["dropped"]}
    out["pack_sha256"] = pack_sha(out)
    return out, dict(report, status="PACK_USED" if not dropped else "PACK_PARTIAL")


def _family(sid):
    s = str(sid).upper()
    return "BB" if s.startswith("BLOODB") else "KB" if s.startswith("KEIBABOOK") else "TSL" if s.startswith("TSL") else s


def information_ledger(art, pack_report, stage, mode):
    """What the preview used and what was missing — stated, never inferred or filled."""
    d = art.get("jra_official_race_card_detail") or {}
    runners = d.get("runners") or []
    n = len(runners)
    odds = sum(r.get("win_odds") is not None for r in runners)
    bw = sum(r.get("current_body_weight") is not None for r in runners)
    ctx = art.get("jra_race_context") or {}
    used, missing = [], []
    used.append(f"JRA公式 出馬表（枠順・馬番・斤量・騎手）{n}頭" if n else None)
    if art.get("jra_official_horse_history"):
        used.append("JRA公式 過去走")
    if art.get("jra_official_person_stats"):
        used.append("JRA公式 騎手・調教師成績")
    if art.get("jra_official_runner_universe"):
        used.append("JRA公式 出走馬（Runner Universe）")
    (used if odds == n and n else missing).append(
        "単勝オッズ・人気" + ("" if odds == n and n else
                         f"（{odds}/{n}頭）" if odds else
                         "（前日発売前のため無し）" if stage == "frame" or mode == "PAST_REPLAY" else "（未発売）"))
    (used if bw == n and n else missing).append("当日馬体重" + ("" if bw == n and n else "（当日発表）"))
    (used if ctx.get("going") else missing).append("馬場状態・天候" + ("" if ctx.get("going") else "（当日発表）"))
    if (art.get("aki_external_observation_status") or {}).get("status") == "PASS":
        used.append("AKI 外部変動（公式2点観測）")
    else:
        missing.append("AKI 外部変動（当日の公式2点観測）")
    fams_kept = sorted({_family(x) for x in pack_report.get("kept") or []})
    for fam, label in (("BB", "BB（BLOOD BIAS 帯域）"), ("KB", "KB（競馬ブック調教 帯域）"), ("TSL", "TSL（帯域）")):
        (used if fam in fams_kept else missing).append(label)
    return [x for x in used if x], missing


# ---------------------------------------------------------------- computation (Rev2 static_and_tickets way)

def compute(intent, env, frozen_at, tag):
    """prepare_production_numerical → compile_production_auto_handoff → build_formal_request → build_mec_plan."""
    import jra_execution_maturity_bridge as B
    from jra_production_auto_handoff import compile_production_auto_handoff
    from minimum_efficient_coverage import build_mec_plan, _active_roles
    from jra_rev2_recompute import _FrozenClock
    orig = intent.get("execution_id") or (intent["race_id"] + "-LIVE-R1")
    rid = f"{intent['race_id']}-EARLY-{tag.upper()}-RESEARCH"
    q = dict(intent, execution_id=rid, prediction_id=rid, original_pre_race_execution_id=orig)
    from jra_aki_no_bet_terminal import ADMISSIBLE as AKI_NO_BET
    with _FrozenClock(B, frozen_at):
        report = B.prepare_production_numerical(q, env, source_execution_id=orig)
        try:
            req = compile_production_auto_handoff(q, env, report, current_authority=B.load_current_authority(),
                                                  frozen_at=frozen_at)
        except Exception as e:  # noqa: BLE001
            # Production records these AKI refusals as a zero-exposure NO_BET (見送り); so does the preview.
            if str(e) not in AKI_NO_BET:
                raise
            sp = ((report.get("static_owner_executable_diagnostic") or {}).get("static_prediction") or {})
            return {"ranking": [str(x) for x in sp.get("ranking") or []],
                    "active_columns": {"W": [], "P2": [], "P3": []}, "aki_action": "NO_BET",
                    "aki_no_bet_reason": str(e), "tickets": [], "investment": 0,
                    "_static_prediction": {"ranking": [str(x) for x in sp.get("ranking") or []]}}
        try:
            req = B.build_formal_request(req, env, source_execution_id=orig)
        except Exception as e:  # noqa: BLE001 - the MEC input is the handoff request either way
            req["_formal_request_error"] = f"{type(e).__name__}:{str(e)[:160]}"
    sp = req.get("static_prediction") or {}
    roles = _active_roles(req)
    out = {"ranking": [str(x) for x in sp.get("ranking") or []],
           "active_columns": {c: sorted((h for h, r in roles.items() if c in r), key=lambda x: int(x) if x.isdigit() else x)
                              for c in ("W", "P2", "P3")},
           "aki_action": (req.get("aki_information_gate") or {}).get("action"),
           "aki_gate_status": (req.get("aki_information_gate") or {}).get("status"),
           "formal_request_error": req.get("_formal_request_error"),
           "supplemental_pack_failure": req.get("supplemental_evidence_pack_failure")}
    try:
        mec = build_mec_plan(req)
        out["tickets"] = mec["tickets"]
        out["investment"] = mec["minimum_required_capital"]
    except Exception as e:  # noqa: BLE001 - an MEC refusal (e.g. AKI no-bet) is itself the result
        out["tickets"], out["investment"], out["mec_refused"] = [], 0, f"{type(e).__name__}:{str(e)[:200]}"
    out["_static_prediction"] = sp
    out["_aki_information_gate"] = req.get("aki_information_gate")
    return out


def ticket_tree(result):
    from jra_ticket_tree_renderer import render_ticket_tree
    sp = result.get("_static_prediction") or {"ranking": result.get("ranking")}
    pseudo = {"static_prediction": {k: v for k, v in sp.items() if k in ("ranking", "aki_jra_v21", "aki_jra_v2")},
              "capital_policy_decision": {"decision": "AKI_REFERENCE_ONLY"},
              "aki_information_gate": result.get("_aki_information_gate") or {},
              "final_prediction_package": {"validation_status": "UNVALIDATED"},
              "final_ticket": {"tickets": result.get("tickets") or [], "no_bet": not result.get("tickets")}}
    try:
        return render_ticket_tree(pseudo)["text"]
    except Exception:  # noqa: BLE001 - the AKI header is optional; the tickets are not
        pseudo["static_prediction"] = {"ranking": result.get("ranking")}
        return render_ticket_tree(pseudo)["text"]


def build_record(*, race, stage, mode, intent, env, art, pack_report, created_at, stage_at, frozen_at, extra=None):
    used, missing = information_ledger(art, pack_report, stage, mode)
    rec = {"profile": PROFILE, "race_id": race["race_id"], "stage": stage, "stage_label": STAGES[stage]["label"],
           "mode": mode, "record_only": True, "reference_only": True, "production_effect": "NONE",
           "signed": False, "settled": False, "counted_in_official_record": False,
           "race": race, "created_at": created_at, "stage_time_nominal": stage_at.isoformat(),
           "computation_frozen_at": frozen_at,
           "source_snapshot_sha256": art.get("source_snapshot_sha256"),
           "information_used": used, "information_missing": missing,
           "supplemental_pack": pack_report, "notice": NOTICE}
    if extra:
        rec.update(extra)
    try:
        res = compute(intent, env, frozen_at, stage)
        tree = ticket_tree(res)
        rec.update(status="COMPUTED" if res.get("tickets") else "NO_BET" if res.get("aki_no_bet_reason") else "NO_TICKETS",
                   static_ranking=res["ranking"], W=res["active_columns"]["W"], P2=res["active_columns"]["P2"],
                   P3=res["active_columns"]["P3"], aki_action=res.get("aki_action"),
                   aki_gate_status=res.get("aki_gate_status"),
                   tickets=res["tickets"], ticket_count=len(res["tickets"]), investment=res["investment"],
                   mec_refused=res.get("mec_refused"), aki_no_bet_reason=res.get("aki_no_bet_reason"),
                   formal_request_error=res.get("formal_request_error"),
                   supplemental_pack_failure=res.get("supplemental_pack_failure"), ticket_tree=tree)
    except Exception as e:  # noqa: BLE001 - record only; a failure is reported, never papered over
        rec.update(status="COMPUTE_ERROR", error=f"{type(e).__name__}:{str(e)[:400]}")
    rec["sha256"] = sha(rec)
    return rec


# ---------------------------------------------------------------- PAST_REPLAY

_PARITY = {}


def parity_control(race_id, intent, env, root=ROOT):
    """Unmodified Revision-1 SOURCE through the same path: its ranking must equal the signed FINAL's."""
    if race_id in _PARITY:
        return _PARITY[race_id]
    final = _j(Path(root) / f"runtime/final_artifacts/{race_id}.json") or {}
    fr = [str(x) for x in (final.get("final_prediction_package") or {}).get("ranking") or []]
    try:
        base = compute(intent, env, intent["prediction_cutoff"], "parity")
        out = {"ranking_equal": base["ranking"] == fr, "replay_ranking": base["ranking"], "final_ranking": fr,
               "tickets_equal": sorted(map(_key, base["tickets"])) == sorted(map(_key, (final.get("final_ticket") or {}).get("tickets") or []))}
    except Exception as e:  # noqa: BLE001
        out = {"ranking_equal": False, "error": f"{type(e).__name__}:{str(e)[:200]}"}
    _PARITY[race_id] = out
    return out


def replay_race(race_id, stage, root=ROOT, now=None):
    from jra_rev2_recompute import source_envelope
    now = now or dt.datetime.now(dt.timezone.utc)
    env = source_envelope(race_id, root)
    intent = _j(Path(root) / f"runtime/jra_formal_intents/{race_id}-LIVE-R1.json")
    if not (env and intent):
        raise EarlyPreviewError("REV1_INPUT_MISSING:" + race_id)
    art0 = env["artifact"]
    grade = grade_from_source(art0)
    require_graded(grade)
    at = stage_time(intent["race_date"], stage)
    art = strip_day_of_facts(art0)
    env2 = dict(copy.deepcopy(env), artifact=art)
    pack, prep = filter_pack(intent.get("supplemental_evidence_pack"), at, replay=True)
    it = {k: v for k, v in intent.items() if k != "supplemental_evidence_pack"}
    if pack:
        it["supplemental_evidence_pack"] = pack
    race = {"race_id": race_id, "race_name": race_name_from_source(art0) or (intent.get("race") or {}).get("race_name"),
            "grade": GRADE_LABEL[grade], "venue": (intent.get("race") or {}).get("venue"),
            "race_date": intent["race_date"], "race_no": intent["race_no"], "scheduled_post_at": intent["scheduled_post_at"]}
    parity = parity_control(race_id, intent, env, root)
    return build_record(race=race, stage=stage, mode="PAST_REPLAY", intent=it, env=env2, art=art, pack_report=prep,
                        created_at=now.isoformat(timespec="seconds"), stage_at=at,
                        frozen_at=intent["prediction_cutoff"],
                        extra={"parity": parity,
                               "replay_basis": ("Revision 1 の署名済み SOURCE から当日の事実（オッズ・人気・馬体重・馬場・天候・"
                                                "AKI 2点観測・同日結果・気象）を除き、帯域パックは段階時刻までに出ていた情報源だけを残した再現。"
                                                "過去走・人物成績は Rev1 取得時点のもの。計算の基準時刻は Rev1 の締切。")})


def graded_rev1_races(race_date, root=ROOT):
    from jra_rev2_recompute import source_envelope
    out = []
    d8 = race_date.replace("-", "")
    for p in sorted((Path(root) / "runtime/jra_formal_intents").glob(f"KM-JRA-*-{d8}-R*-LIVE-R1.json")):
        rid = p.name[:-len("-LIVE-R1.json")]
        env = source_envelope(rid, root)
        if env and grade_from_source(env["artifact"]) in GRADE_LABEL:
            out.append(rid)
    return out


def replay(race_date, stage, race=None, root=ROOT):
    done = []
    for rid in ([race] if race else graded_rev1_races(race_date, root)):
        rec = replay_race(rid, stage, root)
        _write(out_dir(race_date, root) / f"{rid}.{stage}.json", rec, root)
        done.append({"race_id": rid, "stage": stage, "status": rec["status"]})
    write_presentation(race_date, root)
    return done


# ---------------------------------------------------------------- LIVE (GitHub Actions: official JRA reachable)

def discover_graded(race_date, *, meetings=None, resolve=None, fetch_card=None):
    """Official JRA graded flat races on race_date: [{venue, meeting_key, race_no, post_time, title, grade}]."""
    from jra_race_day_resolver import resolve_meetings, resolve_day, official_jump_race
    from jra_race_card_detail import _discover_and_fetch, _decode
    meetings = meetings or resolve_meetings
    resolve = resolve or resolve_day
    fetch_card = fetch_card or (lambda d, k, n: (lambda r: _decode(r[0], r[1].get("content-type", "")))(
        _discover_and_fetch(d, k, n)))
    found = []
    for venue in meetings(race_date):
        key, races = resolve(race_date, venue)
        for r in races:
            raw = str(r.get("raw") or "")
            if "オープン" not in raw or official_jump_race(r) or "障害" in raw:
                continue
            g = grade_from_card_html(fetch_card(race_date, key, r["race_no"]))
            if g in GRADE_LABEL:
                found.append({"venue": venue, "meeting_key": key, "race_no": r["race_no"], "post_time": r["post_time"],
                              "title": r.get("title"), "grade": g, "row": r})
    return found


def _ephemeral_signer():
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
    from cryptography.hazmat.primitives import serialization
    key = Ed25519PrivateKey.generate()
    raw = key.private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw, serialization.NoEncryption())
    os.environ["KM_JRA_SOURCE_PRIVATE_KEY_B64"] = base64.b64encode(raw).decode()
    os.environ["KM_JRA_SOURCE_SIGNER_KEY_ID"] = "KM-JRA-EARLY-PREVIEW-RESEARCH-EPHEMERAL"


def live_race(race_date, stage, g, root=ROOT, now=None):
    from jra_race_day_resolver import build_intent, attach_supplemental_pack
    now = now or dt.datetime.now(dt.timezone.utc)
    intent = build_intent(race_date=race_date, venue=g["venue"], race_no=g["race_no"], meeting_key=g["meeting_key"],
                          race=g["row"])
    # Research cutoff: the stage observation time, never the race-day cutoff; the SOURCE must freeze before it.
    cutoff = (now + dt.timedelta(minutes=30)).astimezone(JST).replace(microsecond=0).isoformat()
    intent.update(prediction_cutoff=cutoff, external_dispatch_deadline_at=cutoff,
                  temporal_mode="EARLY-PREVIEW-RESEARCH", execution_id=intent["race_id"] + "-EARLY-" + stage.upper())
    intent = attach_supplemental_pack(intent, root)
    payload = {"family_id": "JRA", "race_id": intent["race_id"], "venue_id": intent["venue_id"],
               "race_date": race_date, "race_no": intent["race_no"], "jra_meeting_key": g["meeting_key"],
               "prediction_cutoff": cutoff, "scheduled_post_at": intent["scheduled_post_at"],
               "require_jma_weather": False, "require_jra_horse_history": False, "require_jra_person_stats": False,
               "require_jra_race_card_detail": False, "require_registered_common_workout": False,
               "require_tsl_shadow": False, "aki_external_two_point": False}
    _ephemeral_signer()
    import app as japp
    env = japp.source_acquire(payload)
    env["receipt_public_key_b64"] = japp._public_b64()
    env["signer_trust_class"] = "RESEARCH_EPHEMERAL_NOT_A_PRODUCTION_SOURCE"
    art = env.get("artifact") or {}
    art.setdefault("aki_external_observation_status", {"status": "MISSING", "reason": "EARLY_PREVIEW_BEFORE_RACE_DAY"})
    pack, prep = filter_pack(intent.pop("supplemental_evidence_pack", None), now, replay=False)
    if pack:
        intent["supplemental_evidence_pack"] = pack
    race = {"race_id": intent["race_id"], "race_name": race_name_from_source(art) or g.get("title"),
            "grade": GRADE_LABEL[g["grade"]], "venue": g["venue"], "race_date": race_date,
            "race_no": intent["race_no"], "scheduled_post_at": intent["scheduled_post_at"]}
    extra = {"source_receipt_status": (env.get("receipt") or {}).get("status"),
             "source_errors": (art.get("errors") or [])[:20], "source_warnings": (art.get("warnings") or [])[:20]}
    require_graded(grade_from_source(art) or g["grade"])
    return build_record(race=race, stage=stage, mode="LIVE", intent=intent, env=env, art=art, pack_report=prep,
                        created_at=now.isoformat(timespec="seconds"), stage_at=stage_time(race_date, stage),
                        frozen_at=cutoff, extra=extra)


def run_live(race_date, stage, root=ROOT, race_no=None, discover=None):
    done = []
    try:
        graded = (discover or discover_graded)(race_date)
    except Exception as e:  # noqa: BLE001 - e.g. the official card is not out yet
        status = {"profile": PROFILE, "race_date": race_date, "stage": stage, "status": "CARD_NOT_AVAILABLE",
                  "error": f"{type(e).__name__}:{str(e)[:300]}",
                  "checked_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")}
        _write(out_dir(race_date, root) / f"_status.{stage}.json", status, root)
        return [status]
    for g in graded:
        if race_no and int(g["race_no"]) != int(race_no):
            continue
        try:
            rec = live_race(race_date, stage, g, root)
        except Exception as e:  # noqa: BLE001
            rec = {"profile": PROFILE, "race_id": f"{g['venue']}-R{g['race_no']}", "stage": stage,
                   "status": "SOURCE_ERROR", "error": f"{type(e).__name__}:{str(e)[:300]}", "production_effect": "NONE"}
        if rec.get("race_id", "").startswith("KM-JRA-"):
            _write(out_dir(race_date, root) / f"{rec['race_id']}.{stage}.json", rec, root)
        done.append({"race_id": rec.get("race_id"), "stage": stage, "status": rec.get("status"),
                     "error": rec.get("error")})
    _write(out_dir(race_date, root) / f"_status.{stage}.json",
           {"profile": PROFILE, "race_date": race_date, "stage": stage, "status": "DONE", "races": done,
            "graded_found": len(graded), "checked_at": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")},
           root)
    write_presentation(race_date, root)
    return done


# ---------------------------------------------------------------- comparison with Revision 1

def _key(t):
    return (str(t.get("bet_type")), tuple(str(x) for x in t.get("selection") or []))


def compare_race(race_id, race_date, root=ROOT):
    final = _j(Path(root) / f"runtime/final_artifacts/{race_id}.json")
    if not final:
        return None
    fr = [str(x) for x in (final.get("final_prediction_package") or {}).get("ranking")
          or (final.get("static_prediction") or {}).get("ranking") or []]
    roles = {}
    for x in final.get("role_registry") or (final.get("final_prediction_package") or {}).get("role_registry") or []:
        if str(x.get("status")) in ("CORE", "PROTECTED", "CONDITIONAL", "RESIDUAL", "TAIL_PROTECTED"):
            roles.setdefault(str(x.get("column")), set()).add(str(x.get("runner_id")))
    fw = sorted(roles.get("W", set()), key=lambda x: int(x) if x.isdigit() else x)
    ft = (final.get("final_ticket") or {})
    fk = {_key(t) for t in ft.get("tickets") or []}
    out = {"profile": PROFILE + "-DIFF", "race_id": race_id, "record_only": True, "production_effect": "NONE",
           "rev1_final_sha256": final.get("sha256"), "rev1_ranking": fr, "rev1_W": fw,
           "rev1_ticket_count": len(fk), "rev1_investment": ft.get("total_investment"),
           "rev1_no_bet": bool(ft.get("no_bet")), "stages": {}}
    res = _j(Path(root) / f"runtime/results/{race_id}.json") or {}
    top3 = [str(x) for x in ((res.get("official_result") or {}).get("top3") or [])]
    if top3:
        out["official_top3"] = top3
    for stage in STAGES:
        rec = _j(out_dir(race_date, root) / f"{race_id}.{stage}.json")
        if not rec or rec.get("status") not in ("COMPUTED", "NO_TICKETS", "NO_BET"):
            continue
        er, ew = rec.get("static_ranking") or [], rec.get("W") or []
        ek = {_key(t) for t in rec.get("tickets") or []}
        top = {h: (er.index(h) + 1 if h in er else None, fr.index(h) + 1 if h in fr else None) for h in fr[:5]}
        row = {"mode": rec.get("mode"), "parity_ranking_equal": (rec.get("parity") or {}).get("ranking_equal"),
               "ranking_equal": er == fr, "top5_early": er[:5], "top5_rev1": fr[:5],
               "rev1_top5_rank_in_early": {h: a for h, (a, _) in top.items()},
               "top1_equal": bool(er and fr and er[0] == fr[0]),
               "W_early": ew, "W_equal": set(ew) == set(fw), "W_added": sorted(set(ew) - set(fw)),
               "W_removed": sorted(set(fw) - set(ew)),
               "tickets_early": len(ek), "tickets_common": len(ek & fk), "tickets_only_early": len(ek - fk),
               "tickets_only_rev1": len(fk - ek), "investment_early": rec.get("investment"),
               "no_bet_early": rec.get("status") == "NO_BET", "no_bet_equal": (rec.get("status") == "NO_BET") == out["rev1_no_bet"]}
        if top3:
            row["winner_rank_early"] = er.index(top3[0]) + 1 if top3[0] in er else None
            row["winner_rank_rev1"] = fr.index(top3[0]) + 1 if top3[0] in fr else None
        out["stages"][stage] = row
    if not out["stages"]:
        return None
    out["sha256"] = sha(out)
    _write(out_dir(race_date, root) / f"{race_id}.diff.json", out, root)
    return out


def compare(race_date, root=ROOT):
    d = out_dir(race_date, root)
    rids = sorted({p.name.split(".")[0] for p in d.glob("KM-JRA-*.*.json") if not p.name.endswith(".diff.json")})
    done = [x for x in (compare_race(r, race_date, root) for r in rids) if x]
    write_presentation(race_date, root)
    return done


# ---------------------------------------------------------------- presentation / delivery text

def _post_label(post):
    t = _t(post).astimezone(JST)
    wd = "月火水木金土日"[t.weekday()]
    return f"{t.month}/{t.day}（{wd}）{t:%H:%M}"


def delivery_message(rec):
    race = rec.get("race") or {}
    head = f"【参考・早期版】{race.get('race_name') or rec['race_id']}（{race.get('grade', '')}） {_post_label(race['scheduled_post_at'])}発走"
    lines = [head, f"{rec['stage_label']}（{'過去レースでの試し' if rec.get('mode') == 'PAST_REPLAY' else '記録のみ・参考'}）", ""]
    if rec.get("status") in ("COMPUTED", "NO_TICKETS", "NO_BET"):
        lines.append("Static 順位：" + "-".join(rec.get("static_ranking") or []))
        lines.append(f"W：{','.join(rec.get('W') or []) or 'なし'}／P2：{','.join(rec.get('P2') or []) or 'なし'}／P3：{','.join(rec.get('P3') or []) or 'なし'}")
        lines += ["", "```", rec.get("ticket_tree") or "買い目\n└─ 券面なし", "```"]
        if rec.get("aki_no_bet_reason"):
            lines.append("見送り（本番と同じ AKI の見送り規則）：" + rec["aki_no_bet_reason"])
        if rec.get("mec_refused"):
            lines.append("券面なしの理由：" + rec["mec_refused"][:160])
    else:
        lines.append("計算できませんでした：" + str(rec.get("error") or rec.get("status"))[:200])
    lines += ["", "欠けた情報：" + ("、".join(rec.get("information_missing") or []) or "なし"),
              "使った情報：" + "、".join(rec.get("information_used") or []), "", NOTICE, FOOTER]
    return "\n".join(lines)


def write_presentation(race_date, root=ROOT):
    d = out_dir(race_date, root)
    recs = [_j(p) for p in sorted(d.glob("KM-JRA-*.json")) if p.name.count(".") == 2 and not p.name.endswith(".diff.json")]
    recs = [r for r in recs if r]
    lines = [f"# 中央版 重賞の早期参考版 {race_date}", "", NOTICE, ""]
    for r in sorted(recs, key=lambda r: (r["race_id"], list(STAGES).index(r["stage"]))):
        lines += ["## " + delivery_message(r).split("\n")[0], "", delivery_message(r).split("\n", 1)[1], ""]
        diff = _j(d / f"{r['race_id']}.diff.json")
        if diff and r["stage"] in diff.get("stages", {}):
            s = diff["stages"][r["stage"]]
            lines += [f"本番 Rev1 との差：順位一致 {s['ranking_equal']}・1位一致 {s['top1_equal']}・W 一致 {s['W_equal']}"
                      f"（追加 {s['W_added']}／除外 {s['W_removed']}）・券面 共通 {s['tickets_common']}点／早期のみ {s['tickets_only_early']}点／本番のみ {s['tickets_only_rev1']}点", ""]
    if recs:
        _write(d / "presentation.md", "\n".join(lines) + "\n", root)
    return d / "presentation.md"


# ---------------------------------------------------------------- entry point (cloud session → Actions)

def _in_actions():
    return os.environ.get("GITHUB_ACTIONS") == "true"


def _gh(*args, check=True):
    r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, timeout=60)
    if check and r.returncode:
        raise EarlyPreviewError("GH_API_FAILED:" + r.stderr[:300])
    return json.loads(r.stdout) if r.stdout.strip() else {}


def dispatch_and_wait(race_date, stage, timeout_s=3000, poll_s=30):
    """Run the LIVE preview in GitHub Actions (official JRA reachable there), then pull the records."""
    started = dt.datetime.now(dt.timezone.utc) - dt.timedelta(seconds=5)
    _gh("-X", "POST", f"repos/{REPO}/actions/workflows/{WORKFLOW}/dispatches",
        "-f", "ref=main", "-f", "inputs[mode]=live", "-f", f"inputs[date]={race_date}", "-f", f"inputs[stage]={stage}")
    run, deadline = None, time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        time.sleep(poll_s)
        runs = _gh(f"repos/{REPO}/actions/workflows/{WORKFLOW}/runs?event=workflow_dispatch&per_page=10").get("workflow_runs") or []
        cands = [r for r in runs if _t(r["created_at"]) >= started]
        if cands:
            run = sorted(cands, key=lambda r: r["created_at"])[0]
            if run.get("status") == "completed":
                break
    # Works on a detached / shallow checkout too: take only the research records from origin/main.
    subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", "origin", "main"], timeout=180, check=False)
    subprocess.run(["git", "-C", str(ROOT), "checkout", "FETCH_HEAD", "--", OUT_REL], timeout=60, check=False)
    return {"run_id": (run or {}).get("id"), "conclusion": (run or {}).get("conclusion"),
            "html_url": (run or {}).get("html_url")}


def deliveries(race_date, stage, root=ROOT):
    d = out_dir(race_date, root)
    return [{"race_id": r["race_id"], "status": r.get("status"), "message": delivery_message(r)}
            for r in (_j(p) for p in sorted(d.glob(f"KM-JRA-*.{stage}.json"))) if r]


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--date", required=True)
    r.add_argument("--stage", required=True, choices=sorted(STAGES))
    r.add_argument("--race-no", type=int)
    r.add_argument("--local", action="store_true", help="compute here (needs the official JRA site)")
    p = sub.add_parser("replay")
    p.add_argument("--date", required=True)
    p.add_argument("--stage", required=True, choices=sorted(STAGES) + ["both"])
    p.add_argument("--race")
    c = sub.add_parser("compare")
    c.add_argument("--date", required=True)
    m = sub.add_parser("messages")
    m.add_argument("--date", required=True)
    m.add_argument("--stage", required=True, choices=sorted(STAGES))
    x = ap.parse_args(argv)
    if x.cmd == "run":
        if x.local or _in_actions():
            res = {"mode": "LOCAL", "races": run_live(x.date, x.stage, race_no=x.race_no)}
        else:
            res = {"mode": "ACTIONS", "workflow": dispatch_and_wait(x.date, x.stage)}
        res["status"] = _j(out_dir(x.date) / f"_status.{x.stage}.json")
        res["deliveries"] = deliveries(x.date, x.stage)
        print(json.dumps(res, ensure_ascii=False, indent=1))
    elif x.cmd == "replay":
        stages = list(STAGES) if x.stage == "both" else [x.stage]   # one process: shared attestation cache
        print(json.dumps([r for st in stages for r in replay(x.date, st, x.race)], ensure_ascii=False, indent=1))
    elif x.cmd == "compare":
        print(json.dumps([{"race_id": d["race_id"], "stages": d["stages"]} for d in compare(x.date)],
                         ensure_ascii=False, indent=1))
    else:
        print(json.dumps(deliveries(x.date, x.stage), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
