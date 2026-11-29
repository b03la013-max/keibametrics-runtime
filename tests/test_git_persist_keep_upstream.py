"""runtime/ops/git_persist_keep_upstream.sh: concurrent write-once freezes must not lose the commit."""
import pathlib
import subprocess

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "runtime/ops/git_persist_keep_upstream.sh"


def sh(cwd, *args):
    return subprocess.run(list(args), cwd=cwd, check=True, capture_output=True, text=True).stdout


def setup(tmp_path):
    origin = tmp_path / "origin.git"
    sh(tmp_path, "git", "init", "-q", "--bare", "-b", "main", str(origin))
    clones = []
    for name in ("a", "b"):
        c = tmp_path / name
        sh(tmp_path, "git", "clone", "-q", str(origin), str(c))
        sh(c, "git", "config", "user.email", "t@t")
        sh(c, "git", "config", "user.name", "t")
        sh(c, "git", "checkout", "-q", "-b", "main")
        clones.append(c)
    a, b = clones
    (a / "README").write_text("x\n")
    sh(a, "git", "add", "README")
    sh(a, "git", "commit", "-qm", "init")
    sh(a, "git", "push", "-q", "origin", "main")
    sh(b, "git", "pull", "-q", "origin", "main")
    return a, b


def write(repo, rel, text):
    p = repo / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


def test_add_add_conflict_keeps_upstream_and_pushes_rest(tmp_path):
    a, b = setup(tmp_path)
    write(a, "runtime/jra_multi_primary/D/R10.json", '{"frozen_by": "loop"}\n')
    sh(a, "git", "add", "-A"); sh(a, "git", "commit", "-qm", "loop"); sh(a, "git", "push", "-q", "origin", "main")
    write(b, "runtime/jra_multi_primary/D/R10.json", '{"frozen_by": "research"}\n')
    write(b, "runtime/jra_role_candidate_forward/R10/pre_result.json", '{"ok": true}\n')
    sh(b, "git", "add", "-A"); sh(b, "git", "commit", "-qm", "research")
    r = subprocess.run(["bash", str(SCRIPT), "runtime/"], cwd=b, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    sh(a, "git", "pull", "-q", "origin", "main")
    assert "loop" in (a / "runtime/jra_multi_primary/D/R10.json").read_text()
    assert (a / "runtime/jra_role_candidate_forward/R10/pre_result.json").exists()


def test_conflict_outside_allowed_prefix_fails(tmp_path):
    a, b = setup(tmp_path)
    write(a, "profiles/x.json", "1\n")
    sh(a, "git", "add", "-A"); sh(a, "git", "commit", "-qm", "a"); sh(a, "git", "push", "-q", "origin", "main")
    write(b, "profiles/x.json", "2\n")
    sh(b, "git", "add", "-A"); sh(b, "git", "commit", "-qm", "b")
    r = subprocess.run(["bash", str(SCRIPT), "runtime/"], cwd=b, capture_output=True, text=True, timeout=120, env={**__import__("os").environ, "PERSIST_SLEEP_UNIT": "0"})
    assert r.returncode != 0
    sh(a, "git", "pull", "-q", "origin", "main")
    assert (a / "profiles/x.json").read_text() == "1\n"


def test_no_conflict_plain_push(tmp_path):
    a, b = setup(tmp_path)
    write(b, "runtime/jra_index_research/x.json", "{}\n")
    sh(b, "git", "add", "-A"); sh(b, "git", "commit", "-qm", "b")
    r = subprocess.run(["bash", str(SCRIPT), "runtime/"], cwd=b, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
