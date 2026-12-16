"""代替経路（区分 C）の予想を作る直前に、手元の runtime の checkout が古くないかを確かめる（記録のみ・本番に影響なし）。

経緯（2026-12-13 開催日の反省 P0）：代替予想 36R のうち 16R（12:26〜14:36 送信）で、送信時点の main のパックには
TSL が入っていたのに、代替予想は TSL×（tsl 成分が全馬 0）で出た。代替予想は手元の
runtime/jra_supplemental_packs/<race_id>.json を読むため、作業用 checkout を pull していなかったと推定。

使い方: python3 runtime/analysis/jra_alt_input_freshness.py check <YYYY-MM-DD> [--rt <runtime の場所>] [--no-fetch]
  終了コード 0=最新、2=手元が古い（main より後のパックがある）→ git pull してから代替予想を作る。
      python3 runtime/analysis/jra_alt_input_freshness.py stamp <race_id> [--rt <runtime の場所>]
  券面の情報源表示に付ける「パックの読み込み時刻と commit」を出す（引き継ぎ ALT_INPUT_FRESHNESS の 2）。
  代替予想（private jra/<D>/alt_predictions/alt_predict.py）からは
      from runtime.analysis.jra_alt_input_freshness import provenance, provenance_label
  で読み、pack_feats() でパックを読んだ直後に provenance(RT, rid) を取り、render() の情報源の行の後ろに
  provenance_label(...) を足す。式・重み・券面は変えない（表示が1行の後ろに伸びるだけ）。
"""
import argparse, datetime as dt, json, subprocess, sys
from pathlib import Path

JST = dt.timezone(dt.timedelta(hours=9))
PACK_DIR = "runtime/jra_supplemental_packs"


def _git(rt, *args):
    return subprocess.run(["git", "-C", str(rt), *args], capture_output=True, text=True, check=True).stdout


def pack_sources(text):
    try:
        d = json.loads(text)
    except ValueError:
        return []
    return sorted({str(s.get("source_id", "")).split("-")[0] for s in d.get("sources", [])})


def compare(rt, d8, ref="origin/main"):
    """各レースのパックについて、手元（作業ツリー）と ref の情報源の違いを返す。"""
    rt = Path(rt)
    names = [n for n in _git(rt, "ls-tree", "--name-only", ref, "runtime/jra_supplemental_packs/").split()
             if f"-{d8}-R" in n]
    stale = []
    for n in names:
        remote = pack_sources(_git(rt, "show", f"{ref}:{n}"))
        p = rt / n
        local = pack_sources(p.read_text()) if p.exists() else []
        missing = [s for s in remote if s not in local]
        if missing:
            stale.append({"race_id": Path(n).stem, "missing_locally": missing})
    return {"date8": d8, "ref": ref, "packs": len(names), "stale": stale, "status": "STALE" if stale else "FRESH"}


def _git_or_none(rt, *args):
    try:
        return _git(rt, *args).strip() or None
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def provenance(rt, race_id, ref="origin/main", now=None):
    """パックを読んだ時点の出どころ：読み込み時刻（JST）、手元の HEAD、ref の commit、
    そのパックを最後に変えた commit、手元と ref のパックの情報源が同じか。fetch はしない（check で済ませる）。"""
    rt = Path(rt)
    rel = f"{PACK_DIR}/{race_id}.json"
    p = rt / rel
    now = now or dt.datetime.now(JST)
    head = _git_or_none(rt, "rev-parse", "--short=10", "HEAD")
    main = _git_or_none(rt, "rev-parse", "--short=10", ref)
    pack_commit = _git_or_none(rt, "log", "-1", "--format=%h", "--abbrev=10", "HEAD", "--", rel)
    local = pack_sources(p.read_text()) if p.exists() else []
    remote_text = _git_or_none(rt, "show", f"{ref}:{rel}")
    remote = pack_sources(remote_text) if remote_text else []
    dirty = bool(_git_or_none(rt, "status", "--porcelain", "--", rel))
    return {
        "race_id": race_id,
        "pack_loaded_at": now.astimezone(JST).isoformat(timespec="seconds"),
        "pack_exists": p.exists(),
        "pack_sources": local,
        "head_commit": head,
        "ref": ref,
        "ref_commit": main,
        "pack_commit": pack_commit,
        "pack_dirty": dirty,
        "missing_vs_ref": [s for s in remote if s not in local],
        "head_is_ref": head is not None and head == main,
    }


def provenance_label(pv):
    """券面の情報源表示に足す短い文字列。例：「パック 12:26 読込・runtime 1a2b3c4d5e（main 一致）」"""
    hhmm = pv["pack_loaded_at"][11:16]
    if not pv["pack_exists"]:
        state = "パックなし"
    elif pv["missing_vs_ref"]:
        state = "main より古い：" + "・".join(pv["missing_vs_ref"]) + " 欠け"
    elif pv["head_is_ref"]:
        state = "main 一致"
    else:
        state = f"main {pv['ref_commit'] or '不明'} と別・パックの情報源は同じ"
    if pv["pack_dirty"]:
        state += "・未コミットの変更あり"
    return f"パック {hhmm} 読込・runtime {pv['head_commit'] or '不明'}（{state}）"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["check", "stamp"])
    ap.add_argument("date", help="check は YYYY-MM-DD、stamp は race_id")
    ap.add_argument("--rt", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--no-fetch", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "stamp":
        pv = provenance(a.rt, a.date)
        pv["label"] = provenance_label(pv)
        print(json.dumps(pv, ensure_ascii=False, indent=1))
        return 2 if pv["missing_vs_ref"] else 0
    if not a.no_fetch:
        _git(a.rt, "fetch", "-q", "origin")
    r = compare(a.rt, a.date.replace("-", ""))
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 2 if r["stale"] else 0


if __name__ == "__main__":
    sys.exit(main())
