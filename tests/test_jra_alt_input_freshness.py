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


def _repo(tmp_path):
    origin, work = tmp_path / "origin", tmp_path / "work"
    origin.mkdir()
    _run(origin, "init", "-q", "-b", "main")
    _run(origin, "config", "user.email", "t@t"); _run(origin, "config", "user.name", "t")
    pk = origin / "runtime/jra_supplemental_packs"; pk.mkdir(parents=True)
    (pk / "KM-JRA-NKY-20261219-R11.json").write_text(_pack(["BLOODB-1", "KEIBABOOK-1"]))
    _run(origin, "add", "."); _run(origin, "commit", "-qm", "a")
    _run(tmp_path, "clone", "-q", str(origin), str(work))
    return origin, work, pk


def test_provenance_fresh_and_stale(tmp_path):
    import datetime as dt
    origin, work, pk = _repo(tmp_path)
    now = dt.datetime(2026, 12, 19, 12, 26, tzinfo=F.JST)
    pv = F.provenance(work, "KM-JRA-NKY-20261219-R11", now=now)
    assert pv["head_is_ref"] and pv["missing_vs_ref"] == [] and pv["pack_commit"] == pv["head_commit"]
    lab = F.provenance_label(pv)
    assert lab.startswith("パック 12:26 読込・runtime ") and "main 一致" in lab
    # main だけ進む（TSL 追加）→ fetch 後の手元は古い
    (pk / "KM-JRA-NKY-20261219-R11.json").write_text(_pack(["BLOODB-1", "KEIBABOOK-1", "TSL-LAST-x"]))
    _run(origin, "commit", "-qam", "b")
    _run(work, "fetch", "-q", "origin")
    pv = F.provenance(work, "KM-JRA-NKY-20261219-R11", now=now)
    assert pv["missing_vs_ref"] == ["TSL"] and not pv["head_is_ref"]
    assert "main より古い：TSL 欠け" in F.provenance_label(pv)
    assert F.main(["stamp", "KM-JRA-NKY-20261219-R11", "--rt", str(work)]) == 2
    _run(work, "pull", "-q", "origin", "main")
    assert F.main(["stamp", "KM-JRA-NKY-20261219-R11", "--rt", str(work)]) == 0


def test_provenance_missing_pack(tmp_path):
    origin, work, pk = _repo(tmp_path)
    pv = F.provenance(work, "KM-JRA-NKY-20261219-R12")
    assert not pv["pack_exists"] and pv["pack_sources"] == []
    assert "パックなし" in F.provenance_label(pv)
