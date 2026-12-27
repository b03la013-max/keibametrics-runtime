"""HQ3_JRA_CP054（Drive 精読 n503）：FINAL と補助情報の入力束（jra_supplemental_packs）の参照の照合。

Astra j60_cases.py（J60Fix 0ef2973c、j60_review.patch 適用後）を tests へ移したもの。架空の git 履歴だけで動く。
- FINAL 側に束の参照（pack_sha256）が無い・外側と内側で食い違う・競走 ID 違い・非辞書の場合は照合済みにしない（UNVERIFIED）
- 予想の後に同名の束が TSL 入りの版に更新されても、反省側の欠けの警告（P0）を消さない。TSL_UNPUBLISHED へ軽くしない
- 参照の無い旧形式は LEGACY_DISK_ONLY と明示し、消費の証明には使わない
記録のみ。正式予想の取得・締切・配信・精算と本番の式・重み・券面は変えない。
"""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "runtime/analysis"))
import jra_governance_review as G
import jra_pack_timing as T
import jra_race_review as R
from test_jra_pack_timing import R1, R2, _day, _final, _git, _pack, _rec

STEP = "SUPPLEMENTAL_EVIDENCE_PACK_VERIFIED"
ALL = ("BLOODB-1", "KEIBABOOK-1", "TSL-new")


def state(tmp_path):
    _day(tmp_path)
    f = _final(tmp_path, R1, "2026-12-05T23:58:03+00:00", "a1")
    _pack(tmp_path, R1, ALL, "v2")
    return f


def write(tmp_path, folder, v):
    path = tmp_path / "runtime" / folder / (R1 + ".json")
    path.write_text(json.dumps(v))


def test_current_requires_link(tmp_path):
    f = state(tmp_path)
    f.pop("execution_stage_manifest")
    assert T.pack_for_final(tmp_path, R1, f) is None


def test_late_update_cannot_clear_alert(tmp_path):
    f = state(tmp_path)
    f.pop("execution_stage_manifest")
    write(tmp_path, "final_artifacts", f)
    r = G.challenges(tmp_path, R1)
    assert r.get("pack_binding") == "UNVERIFIED"
    assert any(
        a["code"] == "PAID_SOURCE_MISSING_IN_PACK"
        and a["severity"] == "P0"
        and a["evidence"]["unverified"]
        for a in r["challenges"]
    )
    assert not any(a["code"] == T.TSL_UNPUBLISHED for a in r["challenges"])


def test_legacy_view_not_consumption(tmp_path):
    f = state(tmp_path)
    f.pop("execution_stage_manifest")
    write(tmp_path, "final_artifacts", f)
    for have in (ALL[:2], ALL):
        write(
            tmp_path,
            "jra_supplemental_packs",
            dict(sources=[dict(source_id=s) for s in have]),
        )
        rec = G.challenges(tmp_path, R1)
        assert rec.get("pack_binding") == "LEGACY_DISK_ONLY"
        assert T.pack_for_final(tmp_path, R1, f) is None
        assert not any(a["code"] == T.TSL_UNPUBLISHED for a in rec["challenges"])
        assert any(
            a["code"] == "PAID_SOURCE_MISSING_IN_PACK" for a in rec["challenges"]
        ) == (len(have) == 2)


def test_review_binding(tmp_path, monkeypatch):
    f = state(tmp_path)
    monkeypatch.setattr(R, "ROOT", tmp_path)
    monkeypatch.setattr(R, "RT", tmp_path / "runtime")
    f.pop("execution_stage_manifest")
    have, feats = R.pack_sources(R1, f)
    assert have.get("_binding") == "UNVERIFIED" and not feats
    assert all(have[k] is None for k in ("TSL-", "BLOODB-", "KEIBABOOK-"))
    assert R.pack_sources(R1)[0]["TSL-"]
    p0, _, _ = R.judge(_rec(info_gaps=["TSL", "BB", "KB"], pack_binding="UNVERIFIED"))
    assert "照合" in p0[0] and "が無い" not in p0[0]


def test_known_history_survives_refresh(tmp_path):
    f = state(tmp_path)
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-qm", "later", when="2026-12-06T09:44:00+09:00")
    p = T.pack_for_final(tmp_path, R1, f)
    assert p["pack_sha256"] == "a1" and len(p["sources"]) == 2
    assert T.pack_matches_final(p, f) is True
    assert G.challenges(tmp_path, R1).get("pack_binding") == "MATCHED"
    f["final_prediction_package"]["execution_stage_manifest"] = f.pop(
        "execution_stage_manifest"
    )
    assert T.pack_for_final(tmp_path, R1, f) == p


@pytest.mark.parametrize(
    "wrong",
    ["race_id", "final_id", "inner_id", "source", "not_object", "missing_sources"],
)
def test_invalid_content(tmp_path, wrong):
    f = state(tmp_path)
    f["execution_stage_manifest"][STEP]["pack_sha256"] = "v2"
    p = T.pack_for_final(tmp_path, R1, f)
    assert p["pack_sha256"] == "v2"
    if wrong == "race_id":
        p["race_id"] = R2
    if wrong == "final_id":
        f["race_id"] = R2
    if wrong == "inner_id":
        f["final_prediction_package"]["race_id"] = R2
    if wrong == "source":
        p["sources"] = [42]
    if wrong == "not_object":
        p = [42]
    if wrong == "missing_sources":
        p.pop("sources")
    write(tmp_path, "jra_supplemental_packs", p)
    assert T.pack_for_final(tmp_path, R1, f) is None


@pytest.mark.parametrize("value", ["v2", False, ["a1"], None, " a1", {}])
def test_manifest_ambiguity(tmp_path, value):
    f = state(tmp_path)
    f["final_prediction_package"]["execution_stage_manifest"] = {
        STEP: dict(pack_sha256=value)
    }
    assert T.final_pack_sha(f) is None
    assert T.pack_for_final(tmp_path, R1, f) is None
    assert T.pack_matches_final({"pack_sha256": "a1"}, f) is None


@pytest.mark.parametrize("payload", ["null", "[]", "true", '"v2"'])
def test_newer_nonobject_history(tmp_path, payload):
    f = state(tmp_path)
    path = tmp_path / T.PACK_REL / (R1 + ".json")
    path.write_text(payload)
    _git(tmp_path, "add", "-A")
    _git(tmp_path, "commit", "-qm", "intermediate", when="2026-12-06T09:40:00+09:00")
    _pack(tmp_path, R1, ALL, "v3")
    assert T.pack_for_final(tmp_path, R1, f)["pack_sha256"] == "a1"


def test_external_disagreement(tmp_path):
    f = state(tmp_path)
    f["execution_stage_manifest"][STEP]["pack_sha256"] = "v2"
    f["final_prediction_package"]["execution_stage_manifest"] = {
        STEP: {"pack_sha256": "a1"}
    }
    assert T.pack_for_final(tmp_path, R1, f) is None
    f["final_prediction_package"]["execution_stage_manifest"] = f[
        "execution_stage_manifest"
    ]
    assert T.pack_for_final(tmp_path, R1, f)["pack_sha256"] == "v2"
