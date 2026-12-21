"""Audit only the allowed public manifests. Does not select or install authority."""

from datetime import datetime, timedelta
import hashlib
import json
import lab as L
import family_authority_guard as G
from jra_aki_capital_preflight import sha

AS_OF = datetime.fromisoformat("2026-12-17T08:00:00+09:00")
PATTERN = "KM_FAMILY_CURRENT_AUTHORITY_*.json"


def strict(root, now, *, expected):
    if now.utcoffset() is None:
        raise ValueError("AUDIT_TIMEZONE_MISSING")
    files = list((root / "profiles").glob(PATTERN))
    matches = []
    for file in files:
        try:
            obj = json.loads(file.read_text())
            stamp = datetime.fromisoformat(obj["effective_at"])
            if stamp.utcoffset() is None:
                raise ValueError
            if "CURRENT-AUTHORITY" in str(obj.get("status")) and stamp <= now:
                matches.append((stamp, obj["manifest_id"]))
        except (ValueError, TypeError, KeyError, OSError) as exc:
            raise ValueError("UNREADABLE_MANIFEST:" + file.name) from exc
    if not matches:
        raise ValueError("NO_CURRENT_MANIFEST")
    latest = max(t for t, _ in matches)
    at_latest = [k for t, k in matches if t == latest]
    if at_latest != [expected]:
        raise ValueError("AMBIGUOUS_OR_UNEXPECTED_AUTHORITY")
    return len(files)


def run():
    path, current = G.resolve_current_authority(L.ROOT, AS_OF)
    number = strict(L.ROOT, AS_OF, expected="KM-FAMILY-CURRENT-AUTHORITY-20261213-R56")
    eff = datetime.fromisoformat(current["effective_at"])
    before = G.resolve_current_authority(L.ROOT, eff - timedelta(microseconds=1))[1]
    assert before["manifest_id"] == current["predecessor"]
    assert G.resolve_current_authority(L.ROOT, eff)[1] == current
    assert before["common_family_components"] == current["common_family_components"]
    assert all(
        v == before["family_scoped_authority"][k]
        for k, v in current["family_scoped_authority"].items()
        if k != "JRA"
    )
    j = current["family_scoped_authority"]["JRA"]
    old = before["family_scoped_authority"]["JRA"]
    changed = sorted(k for k in set(old) | set(j) if old.get(k) != j.get(k))
    static = j["production_static_owner_activation"]
    rookie = j["newcomer_aki_paper_activation"]
    aki = j["aki_v21_activation"]
    raw = {
        **current["r56_change_declaration"]["r55_fingerprints_kept"],
        aki["runtime_path"]: aki["runtime_sha256"],
        aki["feature_compiler_path"]: aki["feature_compiler_sha256"],
        rookie["runtime_path"]: rookie["runtime_sha256"],
        rookie["owner_authorization_record"]: rookie["owner_authorization_record_sha256"],
        static["owner_authorization_record"]: static["owner_authorization_record_sha256"],
        "runtime/jra_static_owner_executable.py": static["policy_source_sha256"],
    }
    canonical = {aki[x]["path"]: aki[x]["sha256"] for x in ["components", "columns"]}
    canonical[rookie["policy_path"]] = rookie["policy_sha256"]
    for file, expected in raw.items():
        assert hashlib.sha256((L.ROOT / file).read_bytes()).hexdigest() == expected, file
    for file, expected in canonical.items():
        assert sha(json.loads((L.ROOT / file).read_text())) == expected, file
    assert j["candidate_mec_r4_shadow"]["production_effect"] == "NONE"
    assert j["candidate_pfs_measurement"]["production_merge_forbidden"]
    assert rookie["purchase_authority"] is False
    assert all(x["automatic_promotion"] is False for x in (static, aki, rookie))
    tests = G.selftest(path)
    assert tests["status"] == "PASS"
    ledger = json.loads((L.ROOT / "profiles/KM_JRA_AUTO_ADOPTION_LEDGER.json").read_text())
    return dict(
        manifests=number,
        selftest=tests,
        authority=current["manifest_id"],
        effective_at=eff.isoformat(),
        predecessor=before["manifest_id"],
        jra_delta=changed,
        raw_sha256=raw,
        canonical_sha256=canonical,
        active=[e["adoption_id"] for e in ledger["entries"] if e["status"] == "ACTIVE"],
        lifecycle=[
            (s["stage_id"], s["owner_class"]) for s in G.load_lifecycle_contract(current)["stages"]
        ],
    )


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
