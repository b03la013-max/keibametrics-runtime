"""代替経路（区分 C）の予想を作る直前に、手元の runtime の checkout が古くないかを確かめる（記録のみ・本番に影響なし）。

経緯（2026-12-13 開催日の反省 P0）：代替予想 36R のうち 16R（12:26〜14:36 送信）で、送信時点の main のパックには
TSL が入っていたのに、代替予想は TSL×（tsl 成分が全馬 0）で出た。代替予想は手元の
runtime/jra_supplemental_packs/<race_id>.json を読むため、作業用 checkout を pull していなかったと推定。

使い方: python3 runtime/analysis/jra_alt_input_freshness.py check <YYYY-MM-DD> [--rt <runtime の場所>] [--no-fetch]
  終了コード 0=最新、2=手元が古い（main より後のパックがある）→ git pull してから代替予想を作る。
式・重み・券面は変えない。
"""
import argparse, json, subprocess, sys
from pathlib import Path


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


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["check"])
    ap.add_argument("date")
    ap.add_argument("--rt", default=str(Path(__file__).resolve().parents[2]))
    ap.add_argument("--no-fetch", action="store_true")
    a = ap.parse_args(argv)
    if not a.no_fetch:
        _git(a.rt, "fetch", "-q", "origin")
    r = compare(a.rt, a.date.replace("-", ""))
    print(json.dumps(r, ensure_ascii=False, indent=1))
    return 2 if r["stale"] else 0


if __name__ == "__main__":
    sys.exit(main())
