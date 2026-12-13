"""Current Authority R56: AKI external observations bound to the SOURCE provider (JRA-VAN). R50-R55 unchanged."""
from copy import deepcopy
from datetime import datetime, timedelta
import hashlib
import json
from pathlib import Path
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "runtime"), str(ROOT / "tests")]

import family_authority_guard as g  # noqa: E402
import jra_aki_versions as V  # noqa: E402
from jra_aki_capital_preflight import AKICapitalError, verify_aki_ticket_binding  # noqa: E402
from minimum_efficient_coverage import build_mec_plan  # noqa: E402
from capital_policy import resolve_capital_policy  # noqa: E402
from test_jra_aki_v21_enacted import fixture  # noqa: E402

R55 = json.loads((ROOT / "profiles/KM_FAMILY_CURRENT_AUTHORITY_20261124_R55.json").read_text())
R56 = json.loads((ROOT / "profiles/KM_FAMILY_CURRENT_AUTHORITY_20261213_R56.json").read_text())
H = lambda p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest()  # noqa: E731


def test_r56_resolves_only_from_its_effective_time():
    eff = datetime.fromisoformat(R56["effective_at"])
    _, a = g.resolve_current_authority(ROOT, now=eff - timedelta(minutes=1))
    assert a["manifest_id"] == R55["manifest_id"]
    _, a = g.resolve_current_authority(ROOT, now=eff + timedelta(minutes=1))
    assert a["manifest_id"] == R56["manifest_id"] and a["predecessor"] == R55["manifest_id"]


def test_r50_to_r55_still_pin_the_original_bytes():
    for f in sorted(ROOT.glob("profiles/KM_FAMILY_CURRENT_AUTHORITY_2026*_R5[0-5].json")):
        act = json.loads(f.read_text())["family_scoped_authority"]["JRA"]["aki_v21_activation"]
        assert act["runtime_sha256"] == H("runtime/jra_aki_v21.py"), f.name
        assert act["feature_compiler_sha256"] == H("runtime/jra_aki_v21_features.py"), f.name
        assert "runtime_path" not in act and not V.is_r56({"family_scoped_authority": {"JRA": {"aki_v21_activation": act}}})
    nc = R55["family_scoped_authority"]["JRA"]["newcomer_aki_paper_activation"]
    assert nc["runtime_sha256"] == H("runtime/jra_aki_dispatch.py")


def test_r56_changes_only_aki_runtime_selection():
    for fam in R55["family_scoped_authority"]:
        if fam != "JRA":
            assert R56["family_scoped_authority"][fam] == R55["family_scoped_authority"][fam]   # LOCAL/BAN untouched
    j55, j56 = R55["family_scoped_authority"]["JRA"], R56["family_scoped_authority"]["JRA"]
    assert {k for k in set(j55) | set(j56) if j55.get(k) != j56.get(k)} == {"aki_v21_activation", "newcomer_aki_paper_activation"}
    a55, a56 = j55["aki_v21_activation"], j56["aki_v21_activation"]
    assert {k for k in set(a55) | set(a56) if a55.get(k) != a56.get(k)} == {
        "runtime_path", "runtime_sha256", "feature_compiler_path", "feature_compiler_sha256"}
    assert a56["components"] == a55["components"] and a56["columns"] == a55["columns"]   # registries/thresholds unchanged
    assert a56["runtime_sha256"] == H(a56["runtime_path"]) and a56["feature_compiler_sha256"] == H(a56["feature_compiler_path"])
    n55, n56 = j55["newcomer_aki_paper_activation"], j56["newcomer_aki_paper_activation"]
    assert {k for k in set(n55) | set(n56) if n55.get(k) != n56.get(k)} == {"runtime_path", "runtime_sha256"}
    assert n56["runtime_sha256"] == H("runtime/jra_aki_dispatch_r56.py")
    skip = {"manifest_id", "status", "effective_at", "predecessor", "family_scoped_authority", "r56_change_declaration"}
    assert {k: v for k, v in R56.items() if k not in skip} == {k: v for k, v in R55.items() if k not in skip}
    assert R56["r56_change_declaration"]["new_numerics"] is False


def test_r56_copies_differ_from_originals_only_where_declared():
    import difflib
    def changed(a, b):
        return [l for l in difflib.unified_diff((ROOT / a).read_text().splitlines(), (ROOT / b).read_text().splitlines(), n=0)
                if l[:1] in "+-" and not l.startswith(("+++", "---"))]
    for a, b, n in (("runtime/jra_aki_v21.py", "runtime/jra_aki_v21_r56.py", 3), ("runtime/jra_aki_dispatch.py", "runtime/jra_aki_dispatch_r56.py", 2)):
        d = changed(a, b)
        assert all("r56" in l.lower() for l in d if l.startswith("+")) and sum(l.startswith("-") for l in d) == n, (b, d)
    feat = changed("runtime/jra_aki_v21_features.py", "runtime/jra_aki_v21_features_r56.py")
    minus = [l for l in feat if l.startswith("-")]
    # the docstring opener gains the R56 note; the only logic line removed is the fixed JRA_OFFICIAL comparison
    assert len(minus) == 2 and sum("'JRA_OFFICIAL'" in l for l in minus) == 1 and any(l.startswith('-"""') for l in minus)


def r56(a):
    out = deepcopy(a)
    out["family_scoped_authority"]["JRA"] = deepcopy(R56["family_scoped_authority"]["JRA"])
    return out


def run(q, s, a):
    selected = V.apply_authorized_v21(q, s, a, root=ROOT)
    mec = build_mec_plan(selected)
    verify_aki_ticket_binding(selected, mec, source=s, current_authority=a, root=ROOT)   # PRE_KRS-style independent recomputation
    return selected, mec, resolve_capital_policy(selected, mec)


@pytest.mark.parametrize("kind", ["solid", "chaotic"])
def test_official_path_identical_under_r55_and_r56(kind):
    q, s, a = fixture(kind)
    old = run(q, s, a)
    new = run(deepcopy(q), deepcopy(s), r56(a))
    for k in ("role_registry", "pair_dispositions", "third_dispositions", "purchased_heads", "aki_information_gate", "aki_column_selection"):
        assert old[0].get(k) == new[0].get(k), k
    assert old[0]["static_prediction"]["aki_jra_v21"] == new[0]["static_prediction"]["aki_jra_v21"]
    assert old[1]["tickets"] == new[1]["tickets"] and old[2]["decision"] == new[2]["decision"]


def jravan(s):
    s = deepcopy(s)
    s["provider"] = "JRAVAN-DATALAB"
    for o in s["aki_external_observations"]:
        o["source_authority"] = "JRAVAN_DATALAB"
    return s


def test_jravan_two_point_observation_opens_the_information_gate_only_under_r56():
    q, s, a = fixture("solid")
    sel, mec, cap = run(q, jravan(s), r56(a))
    assert sel["aki_information_gate"]["action"] == "ALLOW" and sel["aki_information_gate"]["reason"] == "OBSERVED_EXTERNAL_SERIES"
    assert set(sel["static_prediction"]["aki_jra_v21"]["axes"]) >= {"W-AKI", "P2-AKI", "P3-AKI", "ASI", "RSI"}
    with pytest.raises(AKICapitalError, match="AKI_EXTERNAL_OBSERVATION_INVALID"):
        V.apply_authorized_v21(q, jravan(s), a, root=ROOT)   # R55 compiler never accepts JRA-VAN observations


@pytest.mark.parametrize("fault", ["authority_mismatch", "official_on_jravan", "short_interval", "after_freeze", "runner_missing", "single"])
def test_jravan_observation_faults_fail_closed(fault):
    q, s, a = fixture("solid")
    s = jravan(s)
    obs = s["aki_external_observations"]
    if fault == "authority_mismatch":
        s["provider"] = "OTHER"                          # JRA-VAN observations on a non-JRA-VAN SOURCE
    elif fault == "official_on_jravan":
        obs[0]["source_authority"] = "JRA_OFFICIAL"     # mixed authorities
    elif fault == "short_interval":
        obs[0]["observed_at"] = "2026-10-11T09:59:30+09:00"
    elif fault == "after_freeze":
        obs[1]["observed_at"] = "2026-10-11T10:01:00+09:00"
    elif fault == "runner_missing":
        obs[1]["win_odds"].pop("8")
    elif fault == "single":
        obs.pop(0)
    with pytest.raises(AKICapitalError):
        V.apply_authorized_v21(q, s, r56(a), root=ROOT)


def test_r56_fingerprints_are_enforced():
    q, s, a = fixture("solid")
    bad = r56(a)
    bad["family_scoped_authority"]["JRA"]["aki_v21_activation"]["feature_compiler_sha256"] = H("runtime/jra_aki_v21_features.py")
    with pytest.raises(AKICapitalError, match="COMPILER_FINGERPRINT_MISMATCH"):
        V.apply_authorized_v21(q, jravan(s), bad, root=ROOT)


def test_r56_contracts_still_validate():
    for load, check in ((g.load_scope_contract, g.validate_scope_contract),
                        (g.load_lifecycle_contract, g.validate_lifecycle_contract),
                        (g.load_maturity_contract, g.validate_maturity_contract)):
        check(load(R56))
