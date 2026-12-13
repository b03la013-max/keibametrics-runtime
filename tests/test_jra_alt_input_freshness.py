import json, subprocess
from pathlib import Path

from runtime.analysis import jra_alt_input_freshness as F


def _run(cwd, *a):
    subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True)


def _pack(srcs):
    return json.dumps({"sources": [{"source_id": s} for s in srcs]})


def test_detects_stale_checkout(tmp_path):
    origin, work = tmp_path / "origin", tmp_path / "work"
    origin.mkdir()
    _run(origin, "init", "-q", "-b", "main")
    _run(origin, "config", "user.email", "t@t"); _run(origin, "config", "user.name", "t")
    pk = origin / "runtime/jra_supplemental_packs"; pk.mkdir(parents=True)
    (pk / "KM-JRA-NKY-20261213-R11.json").write_text(_pack(["BLOODB-1", "KEIBABOOK-1"]))
    _run(origin, "add", "."); _run(origin, "commit", "-qm", "a")
    _run(tmp_path, "clone", "-q", str(origin), str(work))
    assert F.compare(work, "20261213")["status"] == "FRESH"
    (pk / "KM-JRA-NKY-20261213-R11.json").write_text(_pack(["BLOODB-1", "KEIBABOOK-1", "TSL-LAST-x"]))
    _run(origin, "commit", "-qam", "b")
    assert F.main(["check", "2026-12-13", "--rt", str(work)]) == 2
    r = F.compare(work, "20261213")
    assert r["stale"] == [{"race_id": "KM-JRA-NKY-20261213-R11", "missing_locally": ["TSL"]}]
    _run(work, "pull", "-q", "origin", "main")
    assert F.main(["check", "2026-12-13", "--rt", str(work), "--no-fetch"]) == 0


def test_other_dates_ignored(tmp_path):
    assert F.pack_sources("not json") == []
