from copy import deepcopy
import json
import pytest
import flow
import authority_audit as A
import pedigree_control
from jra_pedigree_corpus import _horse_identity, _source_horses_from_verified_artifact


def test_current_authority_and_contracts():
    a = A.run()
    assert a["authority"].endswith("R56") and a["predecessor"].endswith("R55")
    assert len(a["active"]) == 3


def test_manifest_parse_failure_is_visible(tmp_path):
    d = tmp_path / "profiles"
    d.mkdir()
    back = "KM-FAMILY-CURRENT-AUTHORITY-20980101-R0"
    for n in (1, 2):
        file = d / f"KM_FAMILY_CURRENT_AUTHORITY_FAKE_R{n}.json"
        file.write_text(
            "{"
            if n == 2
            else json.dumps(
                dict(manifest_id=back, status="CURRENT-AUTHORITY", effective_at="2025-01-01T00:00:00Z")
            )
        )
    assert A.G.resolve_current_authority(tmp_path, A.AS_OF)[1]["manifest_id"] == back
    with pytest.raises(ValueError, match="UNREADABLE_MANIFEST"):
        A.strict(tmp_path, A.AS_OF, expected="expected")
    file.unlink()
    with pytest.raises(ValueError, match="AMBIGUOUS_OR_UNEXPECTED"):
        A.strict(tmp_path, A.AS_OF, expected="expected")


def test_pedigree_causal_path():
    cases = pedigree_control.run()
    assert cases["missing_um"]["bvi"] == cases["no_population"]["bvi"] == [50] * 3
    assert cases["four"]["bvi"] == [86.32] * 3 and cases["four_poor"]["bvi"] == [34] * 3
    assert (
        "pedigree_surface" not in cases["three"]["features"]
        and "pedigree_surface" in cases["four"]["features"]
    )
    assert cases["same_name"]["bvi"] == [85.6, 86.32, 86.32]
    assert cases["four"]["measured"] == 2


def test_identity_collision_and_contradiction():
    a = flow.t.baseline(flow.sample())
    rows = _source_horses_from_verified_artifact(a)
    assert len(rows) == 3
    same_name_other_dam = dict(rows[0], dam="架空の別母")
    assert _horse_identity(same_name_other_dam) != _horse_identity(rows[0])
    b = deepcopy(a)
    b["jra_official_horse_history"]["runners"]["1"]["pedigree"]["sire"] = "矛盾する父"
    assert len(_source_horses_from_verified_artifact(b)) == 2
