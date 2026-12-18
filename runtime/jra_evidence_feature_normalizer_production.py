from __future__ import annotations

class EvidenceNormalizationError(ValueError):
    pass

CATEGORIES = {"EXCEPTIONAL","VERY_STRONG","STRONG","POSITIVE","NEUTRAL","MIXED","CAUTION","WEAK","VERY_WEAK"}

def feature(category, evidence_refs, source_fact, rule_id):
    category=str(category).upper().strip()
    if category not in CATEGORIES:
        raise EvidenceNormalizationError(f"BAD_CATEGORY:{category}")
    if not isinstance(evidence_refs,list) or not evidence_refs:
        raise EvidenceNormalizationError("EVIDENCE_REFS_REQUIRED")
    if not str(source_fact).strip() or not str(rule_id).strip():
        raise EvidenceNormalizationError("SOURCE_FACT_AND_RULE_ID_REQUIRED")
    return {"category":category,"evidence_refs":[str(x) for x in evidence_refs],"source_fact":str(source_fact),"rule_id":str(rule_id)}

def percentile_band(p):
    p=float(p)
    if p>=0.95:return "EXCEPTIONAL"
    if p>=0.85:return "VERY_STRONG"
    if p>=0.70:return "STRONG"
    if p>=0.55:return "POSITIVE"
    if p>=0.40:return "NEUTRAL"
    if p>=0.25:return "MIXED"
    if p>=0.15:return "CAUTION"
    if p>=0.05:return "WEAK"
    return "VERY_WEAK"

def rate_band(rate):
    r=float(rate)
    if r>=0.30:return "VERY_STRONG"
    if r>=0.20:return "STRONG"
    if r>=0.14:return "POSITIVE"
    if r>=0.08:return "NEUTRAL"
    if r>=0.04:return "MIXED"
    return "WEAK"

def market_rank_band(rank, field_size):
    rank=int(rank); n=max(1,int(field_size)); q=rank/n
    if rank==1:return "VERY_STRONG"
    if q<=0.20:return "STRONG"
    if q<=0.40:return "POSITIVE"
    if q<=0.67:return "NEUTRAL"
    if q<=0.85:return "MIXED"
    return "WEAK"

def bodyweight_delta_band(delta_kg):
    d=abs(float(delta_kg))
    if d<=4:return "STRONG"
    if d<=10:return "POSITIVE"
    if d<=18:return "NEUTRAL"
    if d<=28:return "CAUTION"
    return "WEAK"

def comment_band(text):
    t=str(text)
    very=["絶好","抜群","文句なし","充実"]
    strong=["上向","良化","楽しみ","期待","順調","好調","仕上がり良好","動き良"]
    caution=["使いつつ","緩い","展開の助け","一変までは","様子","半信半疑","慣れ"]
    if any(x in t for x in very): return "VERY_STRONG"
    if any(x in t for x in strong): return "STRONG"
    if any(x in t for x in caution): return "CAUTION"
    return "NEUTRAL"

# JRA-WORKOUT-FINAL1F-BAND-v1（v2 拡張：U9 で美Ｗ・ポリトラックを追加、Owner 承認 2026-11-15 19:50）。
# 補助パックの JS（runtime/capture/keibabook_bands.js の T・course）と同じ閾値・同じ課程の判定順。
# 2026-12-17 指令「調教評価真正性修復」第1条：Python 側が CW・坂路しか認識せず、美Ｗ（JRA-VAN の「美浦W」）が
# 一律 NEUTRAL になっていた（Astra #751・Claude の反証）。新しい閾値・課程・規則は加えていない。
WORKOUT_FINAL1F_THRESHOLDS = {
    "WOOD": (11.5, 11.8, 12.1, 12.5, 12.9),
    "POLY": (11.3, 11.6, 11.9, 12.3, 12.7),
    "SLOPE": (12.1, 12.4, 12.7, 13.0, 13.5),
}
WORKOUT_FINAL1F_BANDS = ("EXCEPTIONAL", "VERY_STRONG", "STRONG", "POSITIVE", "NEUTRAL")


def workout_course_class(course):
    """JS の course() と同じ順：ＣＷ／CW → WOOD、美Ｗ／美W（JRA-VAN は「美浦W」）→ WOOD、
    栗Ｐ・美Ｐ → POLY、坂 → SLOPE。それ以外は None。Python 既存の HILL（英字表記の坂路）も SLOPE に残す。"""
    import re
    c = str(course or "")
    if re.search(r"ＣＷ|CW", c, re.I):
        return "WOOD"
    if re.search(r"美Ｗ|美W|美浦W|美浦Ｗ", c, re.I):
        return "WOOD"
    if re.search(r"[栗美]Ｐ|[栗美]P", c, re.I):
        return "POLY"
    if "坂" in c or "HILL" in c.upper():
        return "SLOPE"
    return None


def workout_final_1f_band(seconds, course):
    s=float(seconds); co=workout_course_class(course)
    if co is None:
        return "NEUTRAL"   # 課程が判らない場合は従来どおり中立（JS はその行を選ばない）
    for edge, band in zip(WORKOUT_FINAL1F_THRESHOLDS[co], WORKOUT_FINAL1F_BANDS):
        if s <= edge:
            return band
    return "CAUTION"
