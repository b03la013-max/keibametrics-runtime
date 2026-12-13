import subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]


def run(tmp_path, files):
    r = lambda *c: subprocess.run(c, cwd=tmp_path, capture_output=True, text=True)  # noqa: E731
    r("git", "init", "-q"); r("git", "config", "user.email", "t@t"); r("git", "config", "user.name", "t")
    (tmp_path / "a.txt").write_text("x"); r("git", "add", "."); r("git", "commit", "-qm", "base")
    for name, content in files.items():
        p = tmp_path / name; p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(content if isinstance(content, bytes) else content.encode())
    r("git", "add", "."); r("git", "commit", "-qm", "head")
    return subprocess.run([sys.executable, str(ROOT / "scripts/publication_gate.py"), "HEAD^", "HEAD"], cwd=tmp_path,
                          capture_output=True, text=True)


def test_record_shape_inside_code_is_blocked_too(tmp_path):
    p = run(tmp_path, {"runtime/leak.py": 'X = {"b64": "U0U' + "A" * 80 + '"}\n'})
    assert p.returncode == 3, p.stdout


def test_code_and_synthetic_pass(tmp_path):
    p = run(tmp_path, {"runtime/x.py": "def jravan_source(): return 'JRAVAN-DATALAB'\n", "tests/fixtures/f.json": '{"race_id":"KM-JRA-NKY-20990101-R11"}'})
    assert p.returncode == 0, p.stdout


def test_jravan_bundle_and_third_party_raw_blocked(tmp_path):
    for files in ({"d/b.json": '{"race_id":"x","records":{"RA":[{"b64":"UkEy' + "A" * 60 + '","sha256":"0"}]}}'},
                  {"d/c.json": '{"provider": "JRAVAN-DATALAB", "runners": []}'},
                  {"d/e.json": '{"ticket_text":"◎ 3 テスト（予測単勝 3.1）"}'},
                  {"d/p.json.gz": b"\x1f\x8b\x08\x00"},
                  {"d/h.html": "<html><body>x</body></html>"}):
        d = tmp_path / str(abs(hash(str(files)))); d.mkdir()
        p = run(d, files)
        assert p.returncode == 3, (files, p.stdout)
