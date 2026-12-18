"""調教評価真正性修復（2026-12-17 指令）：Python の終い 1F 帯（JRA-VAN・SOURCE 経路）と、補助パックの JS（v2、11/15 Owner 承認）が
同じ課程・同じ時計で同じ帯になること、と登録済みの SOURCE 優先規則の試験。架空の時計だけを使う。
Astra 6.3 の #750 research/astra_central/workout_grid.cjs（8.0〜20.0 秒・0.1 秒刻みの格子）の考え方を再利用。"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime"))
from jra_evidence_feature_normalizer_production import workout_final_1f_band, workout_course_class  # noqa: E402
import jra_source_to_evidence_features as SF  # noqa: E402

GRID = [i / 10 for i in range(80, 201)]                       # 8.0〜20.0 秒（121 点）
EDGES = sorted({e for t in ((11.5, 11.8, 12.1, 12.5, 12.9), (11.3, 11.6, 11.9, 12.3, 12.7), (12.1, 12.4, 12.7, 13.0, 13.5)) for e in t})
BOUNDARY = sorted({round(e + d, 2) for e in EDGES for d in (-0.05, -0.01, 0.0, 0.01, 0.05)})
# 競馬ブックの表記（JS が読む） → JRA-VAN の表記（SOURCE 経路で Python が読む）。ポリは候補 B の対象外なので JS 表記だけ
LABELS = {"栗ＣＷ": "栗東CW", "美Ｗ": "美浦W", "栗坂": "栗東坂路", "美坂": "美浦坂路", "栗Ｐ": None, "美Ｐ": None}


def js_bands(label, seconds):
    if not shutil.which("node"):
        pytest.skip("node なし")
    src = """
global.window = {};
const { __kmBands } = require(%s);
const xs = %s;
const w = xs.map((v, i) => [i + 1, "T", null, [["1/7 " + %s, v]]]);
const [{h}] = __kmBands({date8: "20990110", races: [{id: "S", w, s: []}]});
process.stdout.write(JSON.stringify(h.map(t => t.wspd)));
""" % (json.dumps(str(ROOT / "runtime/capture/keibabook_bands.js")), json.dumps(seconds), json.dumps(label))
    out = subprocess.run(["node", "-e", src], capture_output=True, text=True, check=True).stdout
    return json.loads(out)


@pytest.mark.parametrize("label", list(LABELS))
def test_python_band_equals_js_v2_on_grid_and_boundaries(label):
    xs = [x for x in GRID + BOUNDARY if 8 <= x <= 20]
    ref = js_bands(label, xs)
    assert all(ref), label
    assert [workout_final_1f_band(x, label) for x in xs] == ref                 # 競馬ブック表記
    if LABELS[label]:
        assert [workout_final_1f_band(x, LABELS[label]) for x in xs] == ref     # JRA-VAN 表記（美浦W は修復前 117/121 不一致）


def test_course_classes_and_unknown_course_unchanged():
    assert [workout_course_class(c) for c in ("栗東CW", "美浦W", "栗東坂路", "美浦坂路", "栗Ｐ", "美Ｐ", "HILL")] == \
        ["WOOD", "WOOD", "SLOPE", "SLOPE", "POLY", "POLY", "SLOPE"]
    for c in ("芝", "ダート", "南Ｗ", None, ""):
        assert workout_course_class(c) is None and workout_final_1f_band(11.0, c) == "NEUTRAL"   # 対象外は従来どおり


def _gen(cat, status="MATCHED_UNIQUE"):
    x = SF._feature(cat, "JRA-WORKOUT-FINAL1F-BAND-v1", ["SRC", "REGISTERED_JRA_COMMON:WORKOUT:1"], "f", authority="REGISTERED_JRA_COMMON")
    if status:
        x["registered_match_status"] = status
    return x


def _pack(cat):
    return {"category": cat, "rule_id": "JRA-WORKOUT-FINAL1F-BAND-v1", "evidence_refs": ["SUPP:pack:1:workout_speed"],
            "source_fact": "p", "source_authority": "OWNER_AUTHORIZED_SUPPLEMENTAL", "result_derived": False}


def test_source_priority_matrix():
    # パックなし：SOURCE がそのまま入る（置き換えの記録なし）
    m, c = SF._merge_generated({}, {"workout_speed": _gen("STRONG")})
    assert m["workout_speed"]["category"] == "STRONG" and c == []
    # 一致：SOURCE を採用し、同じ帯だったことを記録
    m, c = SF._merge_generated({"workout_speed": _pack("STRONG")}, {"workout_speed": _gen("STRONG")})
    assert m["workout_speed"]["source_authority"] == "REGISTERED_JRA_COMMON"
    assert c[0]["resolution"] == "REGISTERED_SOURCE_PRIORITY" and c[0]["same_category"] is True
    # 不一致：SOURCE を採用し、置き換えたパックの帯と根拠を記録（二重評価しない＝値は 1 つ）
    m, c = SF._merge_generated({"workout_speed": _pack("NEUTRAL")}, {"workout_speed": _gen("EXCEPTIONAL", "MATCHED_FINAL1F_ONLY")})
    assert m["workout_speed"]["category"] == "EXCEPTIONAL" and len([k for k in m if k == "workout_speed"]) == 1
    assert (c[0]["displaced_category"], c[0]["match_status"], c[0]["same_category"]) == ("NEUTRAL", "MATCHED_FINAL1F_ONLY", False)
    assert c[0]["displaced_evidence_refs"] == ["SUPP:pack:1:workout_speed"]
    # 照合の根拠が無い SOURCE（候補 B 以外の登録共通）：従来どおりパックを保つ
    m, c = SF._merge_generated({"workout_speed": _pack("NEUTRAL")}, {"workout_speed": _gen("EXCEPTIONAL", None)})
    assert m["workout_speed"]["category"] == "NEUTRAL" and c[0]["resolution"] == "EXISTING_PRESERVED / NO_SILENT_OVERWRITE"
    # 他の項目は優先規則の対象外（workout_capability・stable_readiness は競馬ブックのまま）
    g = _gen("STRONG"); 
    m, c = SF._merge_generated({"workout_capability": _pack("NEUTRAL")}, {"workout_capability": g})
    assert m["workout_capability"]["category"] == "NEUTRAL"
