"""2026-12-22 Drive 精読（HQ3_LOCAL_CP022 L22_REVISIONS・L22_VIF、GitHub #834・#835）。
(1) 直前見直しの自動判定は同じ競走の二重保存で 100 件に届かない（保留して現状維持）、判定日より後の行は数えない。
(2) stat_model の共線性診断は完全従属の列を有限の VIF にしない（診断のみ、係数・指紋は不変）。"""
from types import SimpleNamespace

import numpy as np

from runtime.local_autopilot import auto_policy as ap
from runtime.local_autopilot import kiep, stat_model


def _rows(n, rev1=(6000, 4000), rev2=(6000, 3000)):
    return [dict(day=f"2026-12-{1 + i // 11:02d}", key=f"XYZ_{1 + i % 11:02d}", REV1=rev1, REV2=rev2) for i in range(n)]


def test_duplicate_does_not_unlock_revision(tmp_path):
    rows = _rows(99)
    rec = ap.decide_revision(tmp_path, "2026-12-21", rows + [dict(rows[-1])])
    assert rec["action"] == "KEEP"
    assert rec["hold"] == "DUPLICATE_RACE" and rec["unique_races"] == 99


def test_hundred_unique_still_decides(tmp_path):
    rec = ap.decide_revision(tmp_path, "2026-12-21", _rows(100))
    assert rec["action"] == "ADOPT" and "hold" not in rec


def test_rows_after_decision_day_not_counted(tmp_path):
    rows = _rows(99) + [dict(day="2026-12-30", key="XYZ_01", REV1=(6000, 4000), REV2=(6000, 3000))]
    rec = ap.decide_revision(tmp_path, "2026-12-21", rows)
    assert rec["action"] == "KEEP" and rec["races"] == 99


def _diag(cols):
    X = np.zeros((len(cols), len(kiep.INDEX_IDS)))
    X[:, :len(cols[0])] = cols
    return stat_model.diagnostics([SimpleNamespace(X=X)])


def test_perfect_dependence_reported_separately():
    d = _diag([[1, -1, 1], [2, -2, -1], [-1, 1, 1], [-2, 2, -1]])
    a, b, c = kiep.INDEX_IDS[:3]
    assert set(d["vif_dependent"]) == {a, b}
    assert a not in d["vif"] and b not in d["vif"]
    assert abs(d["vif"][c] - 1.0) < 1e-6
    assert a in d["vif_over_10"] and d["vif_method"] == "aux_regression"


def test_matches_inverse_when_full_rank():
    rng = np.random.default_rng(1)
    Z = rng.normal(size=(200, 3))
    Z[:, 2] = Z[:, 0] * 0.8 + rng.normal(size=200) * 0.6
    d = _diag(Z.tolist())
    inv = np.linalg.inv(np.corrcoef(Z, rowvar=False))
    for i, k in enumerate(kiep.INDEX_IDS[:3]):
        assert abs(d["vif"][k] - inv[i, i]) < 0.02
    assert d["vif_dependent"] == [] and d["vif_failed"] == []


def test_three_column_linear_combination():
    rng = np.random.default_rng(2)
    Z = rng.normal(size=(50, 3))
    Z = np.column_stack([Z, Z[:, 0] + 2 * Z[:, 1] - Z[:, 2]])
    d = _diag(Z.tolist())
    assert len(d["vif_dependent"]) == 4
