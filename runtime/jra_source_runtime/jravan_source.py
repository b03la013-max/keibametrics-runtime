"""JRA-VAN Data Lab.（JV-Link）の元レコードから、本番 SOURCE と同じ形の成果物を組む（情報源別の検証経路）。

JRA 公式 HTML の経路（jra_race_card_detail ほか）と並ぶもう一つの経路。HTML の代わりに JV-Data の元レコード
（Shift_JIS 固定長）を受け取り、このモジュール自身が読み直して値を作る。受け取った値をそのまま信用しない：
  * 各レコードの sha256 を照合し、元レコード（gzip+base64）を sources に残す（あとで誰でも読み直せる）。
  * 対象レース（年月日・場・回・日・R）と出走馬（馬番・血統登録番号）をレコードから照合する。
  * 取得時刻 <= 予測の締切、当日レコードに確定成績が入っていないこと（未来情報の混入防止）を確かめる。
  * 過去走は対象日より前のものだけ。別レースの値を写さない（空の形から組む）。
JV-Data は JRA-VAN 規約により契約者本人の私的利用に限る。生成物は非公開の保管場所にだけ置く（公開リポジトリには置かない）。
"""
from __future__ import annotations

import base64
import datetime as dt
import gzip
import hashlib
from typing import Any, Dict, List, Tuple

try:
    from .source_acquisition import sha_obj
except ImportError:  # pragma: no cover
    from source_acquisition import sha_obj

PROFILE = "KM-JRA-JRAVAN-SOURCE-v1"
PROVIDER = "JRAVAN-DATALAB"
VENUE = {"01": ("SPP", "札幌"), "02": ("HKD", "函館"), "03": ("FKS", "福島"), "04": ("NGT", "新潟"), "05": ("TKY", "東京"),
         "06": ("NKY", "中山"), "07": ("CHK", "中京"), "08": ("KYO", "京都"), "09": ("HSN", "阪神"), "10": ("KKR", "小倉")}
GOING = {"1": "良", "2": "稍重", "3": "重", "4": "不良"}
WEATHER = {"1": "晴", "2": "曇", "3": "雨", "4": "小雨", "5": "雪", "6": "小雪"}
CLASS = {"701": "新馬", "702": "未出走", "703": "未勝利", "005": "1勝クラス", "010": "2勝クラス", "016": "3勝クラス", "999": "オープン"}
SEX = {"1": "牡", "2": "牝", "3": "セ"}
RESULT_KUBUN = {"7", "A", "B"}  # SE データ区分：7=成績(月曜) A/B=地方・海外。当日の出走表に混ざってはならない
# SE 異常区分のうち発走後に決まるもの（4=競走中止 5=失格 6=落馬再騎乗 7=降着）。締切前の出走表に現れてはならない。
# 1=出走取消・2=発走除外・3=競走除外は発走前の事象なので、従来どおり出走集合から外す（scratched）。
# （2026-12-15 追加：P0-A 研究で確定 SE の異常区分 4 が出走集合の判定に漏れた件の fail-closed の強化。生成物の内容は変えない＝版は R3 のまま）
POST_START_ABNORMAL = {"4", "5", "6", "7"}
# 仕様で意味の決まっている発走前の異常区分（1=出走取消・2=発走除外・3=競走除外）。
# これ以外の値（空白・0・4〜7 を除く。例 8・9・X）は仕様外で、従来どおり出走集合から外す（scratched）が、
# 黙って取消と同じに扱われないよう warnings に「JRAVAN_SE_ABNORMAL_UNRECOGNIZED:<馬番>:<値>」を残す（記録のみ。
# 出走集合・指数・券面は変えない。正常な入力では warnings は空のままで生成物は従来と同一）。
# （2026-12-21 追加：Astra 6.3 HQ3_JRA_CP018 の当日 SE 試験で、意味未確定の 8・9・X が 180例とも非出走に入る件。
#   受領時に保留する案は #729 のコメントで返却済み。保留に切り替えるかは発生の実例を見てから判断する）
PRE_START_ABNORMAL = {"1", "2", "3"}
# KS・CH（騎手・調教師マスタ）のヘッダ 3 桁目はデータ区分（1=新規・2=更新・0=削除＝提供ミスによる削除レコード）で、17 桁目の抹消区分とは別。
# HC・WC は data_kubun "0" を除いているが、KS・CH は区分を見ずに作成日の最新行を使うため、最新行が削除指示でもその成績が計算に入る。
# 記録のみ：計算に使う行（版ごとの選択後、同じコードは最後に採られる行）のデータ区分が 0 なら
# warnings に「JRAVAN_PERSON_MASTER_DELETE_RECORD:<KS|CH>:<コード>」を残す。値・出走集合・指数・券面は変えない。
# 正常な入力では warnings は増えず生成物は従来と同一。除く・保留にするかは実データの発生件数を見てから判断する。
# （2026-12-21 追加：Astra 6.3 HQ3_JRA_CP020 の架空 60 条件×KS・CH で削除行の値の差が 20 指数・W・券面に届く反例。#747 のコメント 7902309686）
PERSON_DELETE_KUBUN = "0"
# （2026-12-21 追加：Astra 6.3 HQ3_JRA_CP021、#747 コメント 7906359046）
# ①R4 以降、同じコード・同じ最新作成日に通常行と削除行が並ぶと、選ばれた通常行には削除の印が無く上の警告が出ない（競合数 1 だけが残る）。
#   記録のみ：その場合は warnings に「JRAVAN_PERSON_MASTER_DELETE_CONFLICT:<KS|CH>:<コード>」を残す。値・選ぶ行は変えない。
# ②後から足した記録のみの警告（下の LATE_WARNING_FAMILIES）は、足す前に作った SOURCE を今のコードで作り直すと warnings だけが
#   食い違う（架空 264 条件中 112 件）。verify_artifact_raw は、保存物にその系統の警告が 1 件も無いときに限り、作り直した側の
#   その系統を「足す前の作成版」として比べず、notes に REGENERATION_LATE_WARNING_FAMILY_ABSENT:<系統> を残す。
#   保存物に 1 件でもあれば従来どおり完全一致で比べる（警告を無視して通すのではなく、作成版を保存物から確定する）。
# （2026-12-28 追加：Astra 6.3 HQ3_JRA_CP066 の架空 2099 年 3 頭の反例。中央版精読タスク）
# AV（出走取消・競走除外）は競走キーが合えば発表時刻を見ずに出走集合から外していた（O1・WH・WE・JC・TC は取得時刻と照合済み）。
# 記録のみ：対象競走の AV のうち、発表月日時分が取得（凍結）時刻より後・発表時刻が不明/不正（00000000 を含む）・
# 出走表（SE）に無い馬番のものは warnings に「JRAVAN_AV_UNVERIFIED:<馬番>:<AFTER_COLLECTION|ANNOUNCED_INVALID|RUNNER_UNKNOWN>」を残す。
# 出走集合・版（R7 のまま）・指数・券面は変えない。正常な入力では warnings は増えず生成物は従来と同一。
# 受領時に保留（fail-closed）へ切り替えるかは、実束での発生件数（日・版別）を見てから判断する（CP066 の j75_av.patch は保留案）。
AV_UNVERIFIED = "JRAVAN_AV_UNVERIFIED"
LATE_WARNING_FAMILIES = ("JRAVAN_SE_ABNORMAL_UNRECOGNIZED", "JRAVAN_PERSON_MASTER_DELETE_RECORD",
                         "JRAVAN_PERSON_MASTER_DELETE_CONFLICT", AV_UNVERIFIED)
JST = dt.timezone(dt.timedelta(hours=9))


class JravanSourceError(ValueError):
    pass


def F(b: bytes, pos: int, n: int) -> str:
    return b[pos - 1:pos - 1 + n].decode("cp932", errors="replace").replace("　", " ").strip()


def I(b: bytes, pos: int, n: int):
    s = F(b, pos, n)
    return int(s) if s.isdigit() else None


def surface_of(track: str):
    t = int(track) if str(track).isdigit() else 0
    return "芝" if 10 <= t <= 22 else "ダ" if 23 <= t <= 29 else "障" if t >= 51 else None


# 障害戦の表現（R2）：JRA 公式の SOURCE と同じく、走路の芝・ダートで表す。RA の芝・ダートの馬場状態の有無で決める
# （両方あり＝「芝ダ」・馬場「芝/ダ」、ダートのみ＝「ダ」、他は「芝」）。2026-12-13 の C1 照合（12/5・12/6）で公式と一致を確認。
# R1（障）の記録は R1 のまま再生成する。
# R3（2026-12-14 P0-C 架空レース試験で検出）：取消・除外（AV・SE 異常区分）の馬を「出走する馬の集合」（official_runner_universe・
# jra_official_runner_universe）から外す。JRA 公式経路（jra_runner_universe.enrich_source_artifact）と同じく、
# 全登録馬は jra_declared_runner_universe（DECLARED）に、出走する馬だけを ACTIVE に置く。R2 以前は取消馬も順位・買い目の母集団に
# 入っていた（試験 P0C-20261214T0930 の KM-JRA-NKY-20261217-R10 で取消の 14 番が 10 位に入った）。R2 以前の記録は記録どおり再生成する。
# R4（2026-12-16 P0 KS・CH マスタ重複プローブで検出）：蓄積 DB の保存キーが仕様キー（コード 5 桁）より細かく、同じ騎手・調教師コードの
# 行が 2 行残ることがある（抹消区分などが違う）。R3 以前は束の中で後の行が勝ち、データ作成日の古い行が使われる場合があった
# （2026-11-01 以降に騎乗・管理したコードで KS 1・CH 1）。R4 から同じコードはデータ作成日（ヘッダ 4〜11 桁）の最新の行を使う
# （同日は後の行）。R3 以前の記録は記録どおり再生成する。
# R5（2026-12-17 Astra 6.3 の #741 独立監査の指摘 3 件への対応）：
#   ①未来情報：変更なし。既に全版で、作成日がレース日より後の KS・CH（と PAST_RA・PAST_SE・UM）の行は止めている
#     （JRAVAN_FIXED_RECORD_MADE_AFTER_TARGET、build_artifact の「固定情報の作成日は対象日以前」）。試験を追加して固定した。
#     12/13 本番束 25 レース：KS 345 行・CH 330 行すべてレース日より前。
#   ②同じコード・同じ作成日の行が複数あるとき、束の並び順に依らず決まるよう、行の内容（バイト列）の大きい方を使う
#     （R4 は後の行）。件数を jravan_provenance.person_master_same_made_conflicts に記録する。実データでは 0 件（12/13 本番束・11/22〜12/13 書き出し）。
#   ③版の比較を文字列（"R10" < "R4" になる）から番号の比較に変える（rev_num）。R1〜R4 の結果は変わらない。
# R4 以前の記録は記録どおり再生成する。
# R6（2026-12-17 Astra #751 の追加指摘、#754 で実装・R6 以降のみ有効）：候補 B の照合で、トレセン欠損・終い 1F 欠損・調教日より前に
#   取得された識別を照合しない（MATCH_GUARD_MIN_REVISION）。2026-12-21 に既定へ引き上げ。12/19・12/20 の実戦束 72 競走では
#   1 競走 1 頭（終い 1F が双方欠損で一致扱いになっていた）だけが照合なしに変わり、他の値は同一。R5 以前の記録は記録どおり再生成する。
# R7（2026-12-24 準備、2026-12-28 Owner 承認で既定へ引き上げ）：SE のブリンカー区分（295 桁目、0=未使用・1=使用）から
#   jra_official_equipment_declarations（JRA 公式経路の parse_equipment_declarations と同じ形：runners[馬番].blinker_declared・state・
#   complete・declared_count）を出す。出走する馬（ACTIVE）だけを対象にし、0・1 以外の値は UNKNOWN（complete=False）。
#   事前確認（PE research/jravan_blinker_vs_official_probe.py・jravan_blinker_prerace_probe.py）：12/5・12/6 の確定 SE と JRA 公式出馬表の
#   ブリンカー印が 887 頭全部一致、12/13・19・20 の発走前の SE（データ区分 2、締切前の取得）と確定 SE が 1,422 頭全部一致。
#   本番の 20 指数・券面はこの項目を読まない（研究側の CH_EQUIP・ブリンカー初装着だけが読む）。実戦束での回帰
#   （追加項目以外は R6 と同一）と C1 再照合の合格を確認して引き上げた。R6 以前の記録は記録どおり再生成する（この項目を作らない）。
EQUIPMENT_MIN_REVISION = 7
ADAPTER_REVISION = "R7"


def rev_num(rev: str) -> int:
    """'R5' → 5。版の前後は番号で比べる（文字列比較だと R10 が R4 より前になる）。"""
    # 表記は "R" と先頭 0 なしの ASCII 数字だけ（"R05"・"r5"・全角は不正。記録の版の文字列と番号を 1 対 1 にする）
    if not (isinstance(rev, str) and len(rev) >= 2 and rev[0] == "R" and rev[1:].isascii() and rev[1:].isdigit() and rev[1] != "0"):
        raise JravanSourceError(f"JRAVAN_ADAPTER_REVISION_INVALID:{rev!r}")
    return int(rev[1:])


def hurdle_surface(turf_going_code: str, dirt_going_code: str):
    t, d = turf_going_code not in ("", "0"), dirt_going_code not in ("", "0")
    return "芝ダ" if t and d else "ダ" if d else "芝"


def race_key(b: bytes) -> str:
    return F(b, 12, 4) + F(b, 16, 4) + F(b, 20, 2) + F(b, 22, 2) + F(b, 24, 2) + F(b, 26, 2)


def race_id_of(key: str) -> str:
    return f"KM-JRA-{VENUE[key[8:10]][0]}-{key[:8]}-R{int(key[14:16]):02d}"


def _ts(x) -> dt.datetime:
    return dt.datetime.fromisoformat(str(x).replace("Z", "+00:00"))


def decode_records(entries: List[Dict[str, Any]], kind: str) -> List[bytes]:
    out = []
    for e in entries or []:
        raw = base64.b64decode(e["b64"], validate=True)
        if hashlib.sha256(raw).hexdigest() != e.get("sha256"):
            raise JravanSourceError(f"JRAVAN_RECORD_HASH_INVALID:{kind}")
        if raw[:2].decode("ascii", "replace") != kind[-2:]:
            raise JravanSourceError(f"JRAVAN_RECORD_TYPE_MISMATCH:{kind}")
        out.append(raw)
    return out


def parse_ra(b: bytes, rev: str = "R1") -> Dict[str, Any]:
    cls = next((CLASS.get(F(b, p, 3), F(b, p, 3)) for p in (623, 626, 629, 632, 635) if F(b, p, 3) not in ("", "000")), None)
    surf = surface_of(F(b, 706, 2))
    if rev_num(rev) >= 2 and surf == "障":
        hs = hurdle_surface(F(b, 889, 1), F(b, 890, 1))
        tg, dg = GOING.get(F(b, 889, 1)), GOING.get(F(b, 890, 1))
        going = f"{tg}/{dg}" if hs == "芝ダ" else (dg if hs == "ダ" else tg)
        return dict(_ra_common(b, cls), surface=hs, going=going)
    return dict(_ra_common(b, cls), surface=surf, going=GOING.get(F(b, 889, 1) if surf == "芝" else F(b, 890, 1)))


def _ra_common(b: bytes, cls) -> Dict[str, Any]:
    return dict(key=race_key(b), data_kubun=F(b, 3, 1), name=F(b, 33, 60) or F(b, 573, 20), grade=F(b, 615, 1), race_class=cls,
                weight_rule=F(b, 622, 1), distance_m=I(b, 698, 4), track_code=F(b, 706, 2), post_time=F(b, 874, 4),
                registered=I(b, 882, 2), starters=I(b, 884, 2), weather=WEATHER.get(F(b, 888, 1)),
                meeting_no=I(b, 22, 2), meeting_day=I(b, 24, 2))


def parse_se(b: bytes) -> Dict[str, Any]:
    t = F(b, 339, 4)
    tm = None
    if t.isdigit() and int(t) > 0:
        tm = f"{int(t[0])}:{t[1:3]}.{t[3]}" if t[0] != "0" else f"{int(t[1:3])}.{t[3]}"
    td = F(b, 532, 4)
    f3 = I(b, 391, 3)
    return dict(key=race_key(b), data_kubun=F(b, 3, 1), frame_no=I(b, 28, 1), horse_no=I(b, 29, 2), horse_id=F(b, 31, 10),
                horse_name=F(b, 41, 36), sex=SEX.get(F(b, 79, 1)), age=I(b, 83, 2), trainer_code=F(b, 86, 5), trainer=F(b, 91, 8),
                assigned_weight=(I(b, 289, 3) or 0) / 10 or None, blinker=F(b, 295, 1), jockey_code=F(b, 297, 5), jockey=F(b, 307, 8),
                body_weight=I(b, 325, 3), body_sign=F(b, 328, 1), body_diff=I(b, 329, 3), abnormal=F(b, 332, 1),
                finish=I(b, 335, 2) or None, time=tm, margin=(int(td[1:]) / 10 if td[1:].isdigit() else None) if td else None,
                passing_positions=[x for x in (I(b, 352, 2), I(b, 354, 2), I(b, 356, 2), I(b, 358, 2)) if x],
                win_odds=(I(b, 360, 4) or 0) / 10 or None, popularity_rank=I(b, 364, 2) or None, final3f=(f3 / 10 if f3 else None))


def parse_o1(b: bytes) -> Dict[str, Any]:
    out = dict(key=race_key(b), announced=F(b, 28, 8), kubun=F(b, 3, 1), win={}, place={})
    for i in range(28):
        p = 44 + i * 8
        no = I(b, p, 2)
        if no:
            o = F(b, p + 2, 4)
            out["win"][no] = (int(o) / 10, I(b, p + 6, 2)) if o.isdigit() and int(o) > 0 else (None, None)
    return out


def parse_wh(b: bytes) -> Dict[str, Any]:
    out = dict(key=race_key(b), announced=F(b, 28, 8), rows={})
    for i in range(18):
        p = 36 + i * 45
        no = I(b, p, 2)
        if no:
            out["rows"][no] = (I(b, p + 38, 3), F(b, p + 41, 1), I(b, p + 42, 3))
    return out


def parse_we(b: bytes) -> Dict[str, Any]:
    """天候馬場状態（WE, 42 バイト）。現在状態と変更前状態の両方を持つ。"""
    return dict(date=F(b, 12, 8), venue=F(b, 20, 2), announced=F(b, 26, 8), change=F(b, 34, 1),
                now={"芝": GOING.get(F(b, 36, 1)), "ダ": GOING.get(F(b, 37, 1))},
                before={"芝": GOING.get(F(b, 39, 1)), "ダ": GOING.get(F(b, 40, 1))})


UNANNOUNCED = "00000000"   # JV-Link の初期値（初期状態・未発表）。時刻を持たない


def announced_at(d8: str, mmddhhmm: str) -> dt.datetime:
    """発表月日時分（MMDDHHMM）を日時にする。年は対象レースの年（12/31→1/1 をまたぐ場合は前年）。"""
    if len(mmddhhmm) != 8 or not mmddhhmm.isdigit() or mmddhhmm == UNANNOUNCED:
        raise JravanSourceError("JRAVAN_ANNOUNCED_INVALID")
    try:
        return _announced(d8, mmddhhmm)
    except ValueError:
        raise JravanSourceError("JRAVAN_ANNOUNCED_INVALID")


def av_unverified_reasons(d8: str, mmddhhmm: str, horse_no, declared_nos, collected: dt.datetime) -> List[str]:
    """AV（取消・除外）1 件が取得時点で確かめられない理由（記録のみ、CP066）。空なら確かめられた。"""
    out: List[str] = []
    try:
        if announced_at(d8, mmddhhmm) > collected:
            out.append("AFTER_COLLECTION")
    except JravanSourceError:
        out.append("ANNOUNCED_INVALID")
    if not horse_no or horse_no not in declared_nos:
        out.append("RUNNER_UNKNOWN")
    return out


def _announced(d8: str, mmddhhmm: str) -> dt.datetime:
    y = int(d8[:4]) - (1 if mmddhhmm[:2] == "12" and d8[4:6] == "01" else 0)
    return dt.datetime.strptime(f"{y}{mmddhhmm}", "%Y%m%d%H%M").replace(tzinfo=JST)


def going_at(we: List[Dict[str, Any]], surface: str, t: dt.datetime, d8: str, fallback):
    """時刻 t に有効だった馬場状態。t 以前の最新の発表、無ければ t 後の最初の変更の「変更前」、無ければ RA の値。"""
    floor = dt.datetime(1900, 1, 1, tzinfo=JST)   # 初期状態（未発表）は当日のどの発表よりも前
    rows = sorted(((floor if w["announced"] == UNANNOUNCED else announced_at(d8, w["announced"])), w)
                  for w in we if w["now"].get(surface) or w["before"].get(surface))
    past = [w for at, w in rows if at <= t and w["now"].get(surface)]
    if past:
        return past[-1]["now"][surface], "JRAVAN-WE-CURRENT"
    later = [w for at, w in rows if at > t and w["before"].get(surface)]
    if later:
        return later[0]["before"][surface], "JRAVAN-WE-BEFORE"
    return fallback, "JRAVAN-RA"


AKI_EXTERNAL_PROFILE = "KM-JRA-AKI-EXTERNAL-TWO-POINT-OBSERVATION-JRAVAN-v1-20261213"
AKI_TARGET_INTERVAL_SECONDS = 75   # 公式経路と同じ目標間隔（登録方針の最小は 60 秒）


def aki_external_series(o1: List[Dict[str, Any]], o1_raw: List[bytes], we: List[Dict[str, Any]], d8: str, surface: str,
                        ra_going, active: set, freeze: dt.datetime):
    """締切前の O1（単勝オッズ）2 時点を正式 AKI の外部観測にする。最新の発表と、それより 75 秒以上前の最新の発表。
    欠け・順序・時刻の不備があれば作らない（理由を返す）。現在の値で過去を埋めない。"""
    rows = []
    for x, raw in zip(o1, o1_raw):
        at = announced_at(d8, x["announced"])
        if at <= freeze:
            rows.append((at, x, raw))
    rows.sort(key=lambda z: z[0])
    if not rows:
        return None, "NO_PRE_FREEZE_O1"
    last = rows[-1]
    prev = [r for r in rows if (last[0] - r[0]).total_seconds() >= AKI_TARGET_INTERVAL_SECONDS]
    if not prev:
        return None, "NO_SECOND_O1_AT_INTERVAL"
    series = []
    for at, x, raw in (prev[-1], last):
        odds = {}
        for no, (v, _pop) in x["win"].items():
            if str(no) in active:
                if not isinstance(v, (int, float)) or not v > 0:
                    return None, f"WIN_ODDS_MISSING:{no}"
                odds[str(no)] = float(v)
        if set(odds) != active:
            return None, "RUNNER_SET_MISMATCH"
        going, basis = going_at(we, surface, at, d8, ra_going)
        if not going:
            return None, "GOING_UNKNOWN"
        rsha = hashlib.sha256(raw).hexdigest()
        series.append({"observed_at": at.isoformat(), "production_fact_authority": True, "source_authority": "JRAVAN_DATALAB",
                       "evidence_refs": ["JRAVAN-O1:" + rsha],
                       "source_fact": {"source_id": "JRAVAN-O1", "record_sha256": rsha, "announced": x["announced"],
                                       "data_kubun": x["kubun"], "fields": "O1 単勝オッズ（発表月日時分つき）", "going_basis": basis,
                                       "runner_count": len(odds)},
                       "win_odds": odds, "going": going})
    return series, None


def parse_um(b: bytes) -> Dict[str, Any]:
    nm = lambda i: F(b, 205 + i * 46 + 10, 36)  # noqa: E731
    return dict(horse_id=F(b, 12, 10), sire=nm(0), dam=nm(1), damsire=nm(4))


TRAINING_PROFILE = "KM-JRA-JRAVAN-TRAINING-v1"
TRAINING_WINDOW_DAYS = 60   # 登録済みの選定（JRA-KEIBABOOK-REGISTERED-BAND-CONFORMANCE-v1）と同じ：レース日前 60 日以内の最新
TRESEN = {"0": "美浦", "1": "栗東"}


def parse_training(b: bytes) -> Dict[str, Any]:
    """HC（坂路 60 バイト）・WC（ウッドチップ 105 バイト）。終い 1F＝ラップタイム(200M～0M)。000＝測定不良、999＝99.9 秒以上。"""
    rec = b[:2].decode("ascii", "replace")
    pos = 56 if rec == "HC" else 101
    lap = F(b, pos, 3)
    final1f = (int(lap) / 10) if lap.isdigit() and lap not in ("000", "999") else None
    tre = F(b, 12, 1)
    if rec == "HC":
        course = TRESEN.get(tre, "") + "坂路"
    else:   # 栗東ウッドチップ＝CW コース（1800m 計測）、美浦ウッドチップ＝W コース（2000m 計測）
        course = "栗東CW" if tre == "1" else "美浦W"
    return dict(rec=rec, data_kubun=F(b, 3, 1), made=F(b, 4, 8), tresen=tre, date=F(b, 13, 8), time=F(b, 21, 4),
                horse_id=F(b, 25, 10), course=course, final1f=final1f, lap_raw=lap)


def training_workout(raws: List[bytes], d8: str, runners: List[Dict[str, Any]]) -> Dict[str, Any]:
    """出走馬ごとに、レース日より前 60 日以内の最新の調教（終い 1F が測定できたもの）を 1 本選ぶ。
    全出走馬（ACTIVE）の行を作る（調教が無い馬は final1f=None）。値の帯は登録済みの規則（JRA-WORKOUT-FINAL1F-BAND-v1）が決める。"""
    race_day = dt.datetime.strptime(d8, "%Y%m%d").date()
    by_horse: Dict[str, List[Dict[str, Any]]] = {}
    for b in raws:
        t = parse_training(b)
        if t["made"] > d8:
            raise JravanSourceError("JRAVAN_TRAINING_MADE_AFTER_TARGET")
        if t["date"] >= d8:
            raise JravanSourceError("JRAVAN_TRAINING_NOT_BEFORE_TARGET")
        if t["data_kubun"] == "0":   # 提供ミスによる削除レコード
            continue
        day = dt.datetime.strptime(t["date"], "%Y%m%d").date()
        if (race_day - day).days > TRAINING_WINDOW_DAYS:
            continue
        by_horse.setdefault(t["horse_id"], []).append(t)
    rows = []
    for r in runners:
        if r["status"] != "ACTIVE":
            continue
        cand = [t for t in by_horse.get(r["horse_id"], []) if t["final1f"] is not None and 8 <= t["final1f"] <= 20]
        t = max(cand, key=lambda x: (x["date"], x["time"])) if cand else None
        rows.append(dict(runner_id=r["runner_id"], horse_no=r["horse_no"], horse_id=r["horse_id"],
                         course=(t["course"] if t else None), final1f=(t["final1f"] if t else None),
                         workout_date=(f"{t['date'][:4]}-{t['date'][4:6]}-{t['date'][6:]}" if t else None),
                         workout_time_raw=(f"{t['rec']}:{t['date']}{t['time']}:1F={t['lap_raw']}" if t else None),
                         observed_workout_count=len(by_horse.get(r["horse_id"], [])), provider=PROVIDER))
    w = dict(profile=TRAINING_PROFILE, provider=PROVIDER, selection="LATEST_WITHIN_60_DAYS_BEFORE_RACE_DAY_WITH_VALID_FINAL1F",
             coverage=dict(active=len(rows), with_workout=sum(x["final1f"] is not None for x in rows)), runners=rows)
    w["source_snapshot_sha256"] = sha_obj({k: v for k, v in w.items() if k != "source_snapshot_sha256"})
    return dict(profile=TRAINING_PROFILE, authority="JRAVAN_DATALAB", provider=PROVIDER, status="PASS", workout=w)


SAME_DAY_PROFILE = "KM-JRA-JRAVAN-SAME-DAY-RESULTS-v1"
SAME_DAY_FINAL_KUBUN = {"5", "6", "7"}   # 速報成績（全馬着順確定・コーナー通過順つき）または成績。3 着まで・5 着までの途中段階は使わない


def same_day_results(ra_raws: List[bytes], se_raws: List[bytes], target: Dict[str, Any]) -> Dict[str, Any]:
    """同じ日・同じ場の、対象より前のレースの確定着順（JRA 公式経路の jra_official_same_day_results と同じ形）。
    取得（凍結）時刻 <= 締切の束に入っていたこと自体が、発走前に存在した証拠。対象レース以降は構造的に入れない。"""
    races: Dict[str, Any] = {}
    tkey = target["key"]
    ras = {}
    for b in ra_raws:
        r = parse_ra(b)
        if r["key"][:8] != tkey[:8] or r["key"][8:10] != tkey[8:10]:
            raise JravanSourceError("JRAVAN_SAME_DAY_OTHER_MEETING")
        if int(r["key"][14:16]) >= int(tkey[14:16]):
            raise JravanSourceError("JRAVAN_SAME_DAY_NOT_EARLIER_RACE")
        ras[r["key"]] = r
    by = {}
    for b in se_raws:
        s = parse_se(b)
        if s["key"] not in ras:
            raise JravanSourceError("JRAVAN_SAME_DAY_SE_WITHOUT_RA")
        by.setdefault(s["key"], []).append(s)
    for k, r in sorted(ras.items()):
        rows = by.get(k) or []
        if not rows or any(x["data_kubun"] not in SAME_DAY_FINAL_KUBUN for x in rows):
            continue   # 確定前のレースは使わない
        runners = [dict(runner_id=str(x["horse_no"]), horse_no=x["horse_no"], horse_name=x["horse_name"], finish=x["finish"],
                        passing_positions=x["passing_positions"], final3f=x["final3f"])
                   for x in sorted(rows, key=lambda z: (z["finish"] or 99, z["horse_no"])) if x["finish"]]
        no = int(k[14:16])
        races[str(no)] = dict(race_no=no, runner_count=len(runners), runners=runners, provider=PROVIDER, production_fact_authority=True,
                              race_environment=dict(surface=("ダート" if r["surface"] == "ダ" else r["surface"]), going=r["going"],
                                                    distance_m=r["distance_m"], weather=r["weather"],
                                                    race_type=("OBSTACLE" if r["surface"] == "障" else "FLAT")))
    out = dict(profile=SAME_DAY_PROFILE, provider=PROVIDER, official=False, production_fact_authority=True, result_derived=True,
               target_race_no=int(tkey[14:16]), race_count=len(races), races=races, errors=[], warnings=[], status="PASS",
               rule="同じ日・同じ場で対象より前のレースの確定着順だけ。対象レース以降は入れない")
    out["sha256"] = sha_obj({k: v for k, v in out.items() if k != "sha256"})
    return out


MATCHED_FINAL_PROFILE = "KM-JRA-WORKOUT-JRAVAN-MATCHED-FINAL-v1"   # Owner 2026-12-13 21:12 承認（ChatGPT 指令を Owner が渡した）
KB_COURSE = {"坂": "HC", "ＣＷ": "WC", "Ｗ": "WC"}


def _name(x) -> str:
    import unicodedata
    return "".join(unicodedata.normalize("NFKC", str(x or "")).split())


def _jst_d8(ts) -> str:
    return _ts(ts).astimezone(dt.timezone(dt.timedelta(hours=9))).strftime("%Y%m%d")


MATCH_GUARD_MIN_REVISION = 6   # 識別の欠損・時刻の検査（2026-12-17）は R6 以降。R5 以前の記録は記録された版どおりに再生成で一致する


def matched_final_workouts(raws: List[bytes], ids: List[Dict[str, Any]], d8: str, cutoff: dt.datetime,
                           runners: List[Dict[str, Any]], freeze: dt.datetime | None = None, revision: str = "R1") -> Dict[str, Any]:
    """候補 B：承認済み情報源（競馬ブック）で特定された最終追い切りを、JRA-VAN の HC/WC 原本に 1 対 1 で対応づける。
    同じ馬・同じ日・同じトレセン・同じ種別・終い 1F 一致（全体時計があればそれも一致）で 1 本に決まる場合だけ接続する。
    0 本・2 本以上は接続しない（最新・最速での代用はしない）。帯は既存の JRA-WORKOUT-FINAL1F-BAND-v1（下流、不変）。"""
    recs = []
    for b in raws:
        t = parse_training(b)
        if t["made"] > d8 or t["date"] >= d8:
            raise JravanSourceError("JRAVAN_TRAINING_NOT_BEFORE_TARGET")
        if t["data_kubun"] == "0":
            continue
        # 合計時計：坂路は 4F（35）、ウッドは 10F〜2F の各合計（38・45・…・94）。測定不良（0000）・99.9 秒以上（9999）は除く
        pos = (35,) if t["rec"] == "HC" else (38, 45, 52, 59, 66, 73, 80, 87, 94)
        t["totals"] = [int(F(b, p, 4)) / 10 for p in pos if F(b, p, 4).isdigit() and F(b, p, 4) not in ("0000", "9999")]
        t["sha256"] = hashlib.sha256(b).hexdigest()
        recs.append(t)
    by_no = {}
    for x in ids:
        if _ts(x["captured_at"]) > cutoff or (freeze is not None and _ts(x["captured_at"]) > freeze):
            raise JravanSourceError("KB_WORKOUT_CAPTURED_AFTER_CUTOFF")
        if x["date"] >= d8:
            raise JravanSourceError("KB_WORKOUT_NOT_BEFORE_TARGET")
        if int(x["horse_no"]) in by_no:
            raise JravanSourceError("KB_WORKOUT_DUPLICATE_IDENTIFICATION")
        by_no[int(x["horse_no"])] = x
    rows, stats = [], dict(identified=0, matched=0, no_record=0, ambiguous=0, not_hill_or_wood=0, not_identified=0)
    for r in runners:
        if r["status"] != "ACTIVE":
            continue
        row = dict(runner_id=r["runner_id"], horse_no=r["horse_no"], course=None, final1f=None, match_status="NOT_IDENTIFIED")
        x = by_no.get(r["horse_no"])
        if x is not None and (not _name(x.get("horse_name")) or _name(x["horse_name"]) != _name(r.get("horse_name"))):
            # 馬名が無い・一致しない識別は使わない（枠順確定前の取得など）。馬名の欠損も照合済みにしない
            key = "name_missing" if not _name(x.get("horse_name")) else "name_mismatch"
            stats[key] = stats.get(key, 0) + 1
            row["match_status"] = key.upper(); rows.append(row); continue
        if x is None:
            stats["not_identified"] += 1
        elif x["course"] not in KB_COURSE:
            stats["not_hill_or_wood"] += 1; row["match_status"] = "NOT_HILL_OR_WOOD"
        elif rev_num(revision) >= MATCH_GUARD_MIN_REVISION and (
                x.get("tresen") not in ("栗", "美") or x.get("final1f") is None or _jst_d8(x["captured_at"]) < x["date"]):
            # 2026-12-17（Astra #751 の追加指摘）：トレセン欠損を美浦扱いにしない・終い 1F が欠損した識別を照合しない
            # （双方欠損で一致扱いになるため）・調教日より前に取得された識別は使わない。いずれも照合しない（fail-closed、代用なし）
            key = ("tresen_missing" if x.get("tresen") not in ("栗", "美") else
                   "final1f_missing" if x.get("final1f") is None else "captured_before_workout")
            stats[key] = stats.get(key, 0) + 1; row["match_status"] = key.upper()
        else:
            stats["identified"] += 1
            tre = "1" if x["tresen"] == "栗" else "0"
            cand = [t for t in recs if t["horse_id"] == r["horse_id"] and t["rec"] == KB_COURSE[x["course"]] and t["date"] == x["date"]
                    and t["tresen"] == tre and t["final1f"] == x["final1f"]
                    and (x.get("total") is None or not t["totals"] or any(abs(v - x["total"]) < 1e-9 for v in t["totals"]))]
            if len(cand) == 1:
                t = cand[0]; stats["matched"] += 1
                checked = bool(x.get("total") is not None and t["totals"])
                # 全体時計まで一致（MATCHED_UNIQUE）と、どちらかに全体時計が無く終い 1F だけで照合（MATCHED_FINAL1F_ONLY）を分けて記録
                if not checked:
                    stats["final1f_only"] = stats.get("final1f_only", 0) + 1
                row.update(course=t["course"], final1f=t["final1f"], match_status="MATCHED_UNIQUE" if checked else "MATCHED_FINAL1F_ONLY",
                           total_checked=checked,
                           total_missing_side=(None if checked else ("KEIBABOOK" if x.get("total") is None else "JRAVAN_MEASUREMENT_FAILURE")),
                           workout_date=f"{t['date'][:4]}-{t['date'][4:6]}-{t['date'][6:]}",
                           workout_time_raw=f"{t['rec']}:{t['date']}{t['time']}:1F={t['lap_raw']}", jravan_record_sha256=t["sha256"],
                           identification=dict(source_id=x["source_id"], content_sha256=x["content_sha256"], captured_at=x["captured_at"]))
            else:
                key = "no_record" if not cand else "ambiguous"
                stats[key] += 1; row["match_status"] = key.upper()
        rows.append(row)
    w = dict(profile=MATCHED_FINAL_PROFILE, provider=PROVIDER + "+KEIBABOOK_IDENTIFICATION", runners=rows, stats=stats,
             rule="承認済み情報源で特定した最終追い切り × JRA-VAN 原本の 1 対 1 照合。照合できない馬は値なし（代用なし）")
    w["source_snapshot_sha256"] = sha_obj({k: v for k, v in w.items() if k != "source_snapshot_sha256"})
    return dict(profile=MATCHED_FINAL_PROFILE, authority="JRAVAN_DATALAB_MATCHED_TO_REGISTERED_IDENTIFICATION", status="PASS", workout=w)


def parse_person(b: bytes, kind: str, year: str) -> Dict[str, Any]:
    base = 1016 if kind == "jockey" else 705

    def flat(idx):
        off = base + idx * 1052
        c = [I(b, off + 44 + i * 6, 6) or 0 for i in range(6)]
        st = sum(c)
        return F(b, off, 4), dict(starts=st, wins=c[0], seconds=c[1], thirds=c[2],
                                  win_rate=round(c[0] / st, 3) if st else None,
                                  quinella_rate=round((c[0] + c[1]) / st, 3) if st else None,
                                  top3_rate=round(sum(c[:3]) / st, 3) if st else None)
    y0, cur = flat(0)
    _, car = flat(2)
    return dict(kind=kind, code=F(b, 12, 5), name=F(b, 42, 34), current_year_flat=cur if y0 == year else None,
                career_flat=car, official=False, provider=PROVIDER)


def _source_entry(kind: str, raws: List[bytes], fetched_at: str, cutoff: dt.datetime) -> Dict[str, Any]:
    blob = b"".join(raws)
    snap = dict(source_id="JRAVAN-" + kind, provider=PROVIDER, authority="JRAVAN_DATALAB", official=False,
                record_count=len(raws), record_length=(len(raws[0]) if raws and len({len(r) for r in raws}) == 1 else None),
                record_lengths=[len(r) for r in raws],
                raw_sha256=hashlib.sha256(blob).hexdigest(),
                raw_gzip_b64=base64.b64encode(gzip.compress(blob, mtime=0)).decode(), fetched_at=fetched_at,
                cutoff_relation="PRE_CUTOFF" if _ts(fetched_at) <= cutoff else "POST_CUTOFF", content_type="application/x-jvdata-sjis")
    snap["snapshot_sha256"] = sha_obj({k: v for k, v in snap.items() if k != "raw_gzip_b64"})
    return snap


def latest_person_records(raws: List[bytes], deterministic_tie: bool = False, count_conflicts: bool = False):
    """同じコード（12 桁目から 5 桁）の行が複数あれば、データ作成日（4 桁目から 8 桁）の最新を 1 行だけ残す。
    同じ作成日：R4（deterministic_tie=False）は後の行、R5（True）は束の並び順に依らないよう行の内容（バイト列）の大きい方。
    並びは各コードが最初に現れた順を保つ。count_conflicts=True なら（行, 競合コード数）を返す。
    競合コード数＝最新の作成日に内容の異なる行が 2 つ以上あるコードの数（古い日付の行どうしの違いは数えない。Astra #749 の定義の提案）。"""
    groups: Dict[str, List[bytes]] = {}
    order: List[str] = []
    for b in raws:
        code = F(b, 12, 5)
        if code not in groups:
            order.append(code)
            groups[code] = []
        groups[code].append(b)
    out, conflicts = [], 0
    for code in order:
        rows = groups[code]
        top = max(F(b, 4, 8) for b in rows)
        latest = [b for b in rows if F(b, 4, 8) == top]
        if len(set(latest)) > 1:
            conflicts += 1
        out.append(max(latest) if deterministic_tie else latest[-1])
    return (out, conflicts) if count_conflicts else out


def person_delete_codes(raws: List[bytes]) -> List[str]:
    """計算に使われる行（同じコードは最後の行＝dict の上書きと同じ）のうち、データ区分（3 桁目）が削除のコード。"""
    last: Dict[str, bytes] = {}
    for b in raws:
        last[F(b, 12, 5)] = b
    return sorted(c for c, b in last.items() if F(b, 3, 1) == PERSON_DELETE_KUBUN)


def person_delete_conflict_codes(raws: List[bytes], deterministic_tie: bool = False) -> List[str]:
    """R4 以降の選び方（latest_person_records）で、最新作成日の行に削除行があるのに、選ばれた行が削除行でないコード。"""
    groups: Dict[str, List[bytes]] = {}
    for b in raws:
        groups.setdefault(F(b, 12, 5), []).append(b)
    out = []
    for code, rows in groups.items():
        top = max(F(b, 4, 8) for b in rows)
        latest = [b for b in rows if F(b, 4, 8) == top]
        chosen = max(latest) if deterministic_tie else latest[-1]
        if F(chosen, 3, 1) != PERSON_DELETE_KUBUN and any(F(b, 3, 1) == PERSON_DELETE_KUBUN for b in latest):
            out.append(code)
    return sorted(out)


def _warning_family(w: str) -> str:
    return w.split(":", 1)[0]


def equipment_declarations_from_se(today: List[Dict[str, Any]], active_numbers: List[int], comp) -> Dict[str, Any]:
    """SE のブリンカー区分 → 馬具申告（ブリンカー）。事実の抽出だけ（効果の点数ではない）。0・1 以外の値の馬は UNKNOWN。"""
    by_no = {x["horse_no"]: x["blinker"] for x in today}
    runners = {}
    for no in sorted(int(n) for n in active_numbers):
        v = by_no.get(no)
        state = "DECLARED" if v == "1" else ("NOT_DECLARED_ON_OFFICIAL_CARD" if v == "0" else "UNKNOWN")
        runners[str(no)] = {"horse_no": no, "blinker_declared": True if state == "DECLARED" else (False if v == "0" else None),
                            "state": state}
    complete = bool(runners) and all(r["state"] != "UNKNOWN" for r in runners.values())
    return comp(PROFILE + "-EQUIPMENT", fact_only=True, effect_score_authority=False, complete=complete,
                declared_count=sum(1 for r in runners.values() if r["state"] == "DECLARED"), runners=runners,
                source_field="SE.blinker(295)")


def build_artifact(bundle: Dict[str, Any], prediction_cutoff: str, revision: str | None = None) -> Dict[str, Any]:
    """revision：未指定は最新（ADAPTER_REVISION）。再生成（verify_artifact_raw）は記録された版で作り直す。"""
    rev = revision or ADAPTER_REVISION
    cutoff = _ts(prediction_cutoff)
    collected = _ts(bundle["collected_at"])
    errors: List[str] = []
    if collected > cutoff:
        raise JravanSourceError("JRAVAN_COLLECTED_AFTER_CUTOFF")
    recs = bundle["records"]
    ra_raw = decode_records(recs.get("RA"), "RA")
    if len(ra_raw) != 1:
        raise JravanSourceError("JRAVAN_TARGET_RA_EXACTLY_ONE_REQUIRED")
    ra = parse_ra(ra_raw[0])   # 対象レースは R1 のまま（障害戦は「障」で範囲外として扱い続ける）
    rid = race_id_of(ra["key"])
    if rid != bundle.get("race_id"):
        raise JravanSourceError("JRAVAN_RACE_IDENTITY_MISMATCH")
    d8 = ra["key"][:8]
    d10 = f"{d8[:4]}-{d8[4:6]}-{d8[6:]}"
    post = dt.datetime.strptime(d8 + ra["post_time"], "%Y%m%d%H%M").replace(tzinfo=JST)
    if not cutoff < post:
        raise JravanSourceError("JRAVAN_CUTOFF_NOT_BEFORE_POST")
    se_raw = decode_records(recs.get("SE"), "SE")
    today = [parse_se(b) for b in se_raw]
    if any(x["key"] != ra["key"] for x in today):
        raise JravanSourceError("JRAVAN_RUNNER_RACE_MISMATCH")
    if any(x["data_kubun"] in RESULT_KUBUN or x["finish"] or x["abnormal"] in POST_START_ABNORMAL for x in today):
        raise JravanSourceError("JRAVAN_FUTURE_RESULT_IN_CARD")
    nos = [x["horse_no"] for x in today]
    if len(set(nos)) != len(nos) or not nos:
        raise JravanSourceError("JRAVAN_RUNNER_NUMBERS_INVALID")
    # 取消・除外（AV）と騎手変更（JC）
    scratched = set()
    av_warnings: List[str] = []
    for b in decode_records(recs.get("AV"), "AV"):
        if race_key(b) == ra["key"]:
            av_no = I(b, 36, 2)
            scratched.add(av_no)
            av_warnings += [f"{AV_UNVERIFIED}:{av_no}:{why}" for why in av_unverified_reasons(d8, F(b, 28, 8), av_no, nos, collected)]
    se_warnings: List[str] = list(av_warnings)
    for x in today:
        if x["abnormal"] not in ("", "0"):
            scratched.add(x["horse_no"])
            if x["abnormal"] not in PRE_START_ABNORMAL:
                se_warnings.append(f"JRAVAN_SE_ABNORMAL_UNRECOGNIZED:{x['horse_no']}:{x['abnormal']}")
    # オッズ・馬体重（締切前の発表だけ）
    if ra["registered"] and len(today) != ra["registered"]:
        raise JravanSourceError("JRAVAN_SE_COUNT_NOT_EQUAL_RA_REGISTERED")
    o1_pairs = [(parse_o1(b), b) for b in decode_records(recs.get("O1"), "O1")]
    # 未発表（00000000）の O1 は時点を持たないので使わない
    o1_pairs = sorted([p for p in o1_pairs if p[0]["key"] == ra["key"] and p[0]["announced"] != UNANNOUNCED],
                      key=lambda p: announced_at(d8, p[0]["announced"]))
    o1 = [p[0] for p in o1_pairs]
    wh = [parse_wh(b) for b in decode_records(recs.get("WH"), "WH")]
    # WH は発表月日時分が 0 のことがある（JV-Link 速報）。その場合は取得時刻（<= 締切）だけで時点を担保する。
    wh = [x for x in wh if x["key"] == ra["key"]]
    wh = sorted(wh, key=lambda x: (x["announced"] != "00000000", announced_at(d8, x["announced"]) if x["announced"] != "00000000" else 0))
    we = [w for w in (parse_we(b) for b in decode_records(recs.get("WE"), "WE")) if w["date"] == d8 and w["venue"] == ra["key"][8:10]]
    # 各発表の時刻検証：取得（凍結）時刻より後の発表は存在してはならない
    for x in [r for r in o1 + wh + we if r["announced"] != UNANNOUNCED]:
        if announced_at(d8, x["announced"]) > collected:
            raise JravanSourceError("JRAVAN_ANNOUNCED_AFTER_COLLECTION")
    # 固定情報（過去走・血統・人物成績）の作成日は対象日以前
    for kind in ("PAST_RA", "PAST_SE", "UM", "KS", "CH"):
        for b in decode_records(recs.get(kind), kind):
            if F(b, 4, 8) > d8:
                raise JravanSourceError(f"JRAVAN_FIXED_RECORD_MADE_AFTER_TARGET:{kind}")
    # 騎手変更（JC）・発走時刻変更（TC）：締切前に発表された最新の変更が、出走表（SE）・レース（RA）に反映済みであることを確かめる
    changes = dict(jockey=[], post_time=[])
    jc_last = {}
    for b in decode_records(recs.get("JC"), "JC"):
        if race_key(b) != ra["key"] or F(b, 28, 8) == UNANNOUNCED:
            continue
        if announced_at(d8, F(b, 28, 8)) > collected:
            raise JravanSourceError("JRAVAN_ANNOUNCED_AFTER_COLLECTION:JC")
        c = dict(horse_no=I(b, 36, 2), announced=F(b, 28, 8), jockey_code_after=F(b, 77, 5), jockey_after=F(b, 82, 34),
                 assigned_weight_after=(I(b, 74, 3) or 0) / 10 or None, jockey_code_before=F(b, 120, 5), jockey_before=F(b, 125, 34))
        changes["jockey"].append(c)
        if c["horse_no"] not in jc_last or announced_at(d8, c["announced"]) >= announced_at(d8, jc_last[c["horse_no"]]["announced"]):
            jc_last[c["horse_no"]] = c
    se_by_no = {x["horse_no"]: x for x in today}
    for no, c in jc_last.items():
        x = se_by_no.get(no)
        if x is None or no in scratched:
            continue
        if c["jockey_code_after"].strip("0") == "":
            errors.append(f"JRAVAN_JOCKEY_UNDECIDED:{no}")
        elif x["jockey_code"] != c["jockey_code_after"]:
            raise JravanSourceError(f"JRAVAN_JOCKEY_CHANGE_NOT_REFLECTED:{no}")
        elif c["assigned_weight_after"] and x["assigned_weight"] != c["assigned_weight_after"]:
            raise JravanSourceError(f"JRAVAN_WEIGHT_CHANGE_NOT_REFLECTED:{no}")
    tc = []
    for b in decode_records(recs.get("TC"), "TC"):
        if race_key(b) != ra["key"] or F(b, 28, 8) == UNANNOUNCED:
            continue
        if announced_at(d8, F(b, 28, 8)) > collected:
            raise JravanSourceError("JRAVAN_ANNOUNCED_AFTER_COLLECTION:TC")
        tc.append(dict(announced=F(b, 28, 8), post_time_after=F(b, 36, 4), post_time_before=F(b, 40, 4)))
    if tc:
        last = max(tc, key=lambda c: announced_at(d8, c["announced"]))
        if last["post_time_after"] != ra["post_time"]:
            raise JravanSourceError("JRAVAN_POST_TIME_CHANGE_NOT_REFLECTED")
        changes["post_time"] = tc
    odds = o1[-1]["win"] if o1 else {}
    weights = wh[-1]["rows"] if wh else {}
    # 過去走（対象日より前だけ）
    past_ra = {r["key"]: r for r in (parse_ra(b, rev) for b in decode_records(recs.get("PAST_RA"), "PAST_RA"))}
    past = {}
    for b in decode_records(recs.get("PAST_SE"), "PAST_SE"):
        s = parse_se(b)
        if s["key"][:8] >= d8:
            raise JravanSourceError("JRAVAN_PAST_RUN_NOT_BEFORE_TARGET")
        past.setdefault(s["horse_id"], []).append(s)
    um = {u["horse_id"]: u for u in (parse_um(b) for b in decode_records(recs.get("UM"), "UM"))}
    year = d8[:4]
    ks_raw, ch_raw = decode_records(recs.get("KS"), "KS"), decode_records(recs.get("CH"), "CH")
    person_conflicts = 0
    conflict_warnings = []
    if rev_num(rev) >= 4:
        conflict_warnings = [f"JRAVAN_PERSON_MASTER_DELETE_CONFLICT:{kind}:{c}"
                             for kind, raws in (("KS", ks_raw), ("CH", ch_raw))
                             for c in person_delete_conflict_codes(raws, deterministic_tie=rev_num(rev) >= 5)]
    if rev_num(rev) >= 5:
        ks_raw, n1 = latest_person_records(ks_raw, deterministic_tie=True, count_conflicts=True)
        ch_raw, n2 = latest_person_records(ch_raw, deterministic_tie=True, count_conflicts=True)
        person_conflicts = n1 + n2
    elif rev_num(rev) >= 4:
        ks_raw, ch_raw = latest_person_records(ks_raw), latest_person_records(ch_raw)
    person_warnings = [f"JRAVAN_PERSON_MASTER_DELETE_RECORD:{kind}:{c}"
                       for kind, raws in (("KS", ks_raw), ("CH", ch_raw)) for c in person_delete_codes(raws)] + conflict_warnings
    ks = {p["code"]: p for p in (parse_person(b, "jockey", year) for b in ks_raw)}
    ch = {p["code"]: p for p in (parse_person(b, "trainer", year) for b in ch_raw)}

    def run_row(s):
        r = past_ra.get(s["key"]) or {}
        return dict(date=f"{s['key'][:4]}-{s['key'][4:6]}-{s['key'][6:8]}", venue=VENUE.get(s["key"][8:10], ("", ""))[1],
                    finish=s["finish"], field_size=r.get("starters"), popularity_rank=s["popularity_rank"],
                    assigned_weight=s["assigned_weight"], distance_m=r.get("distance_m"), surface=r.get("surface"), time=s["time"],
                    going=r.get("going"), body_weight=s["body_weight"], final3f=s["final3f"], margin=s["margin"],
                    passing_positions=s["passing_positions"], passing_positions_parser="JRAVAN-SE-CORNER-v1", jockey=s["jockey"],
                    race_class_text=r.get("race_class"), race_name=r.get("name"), provider=PROVIDER, jv_key=s["key"])

    detail, universe, hist, persons, market = [], [], {}, {}, []
    for x in sorted(today, key=lambda z: z["horse_no"]):
        no = x["horse_no"]
        runs = [run_row(s) for s in sorted(past.get(x["horse_id"], []), key=lambda z: z["key"], reverse=True)
                if s["data_kubun"] in RESULT_KUBUN]
        status = "CANCELLED" if no in scratched else "ACTIVE"
        ped = um.get(x["horse_id"]) or {}
        wo, pop = odds.get(no, (None, None))
        bw = weights.get(no)
        car = dict(starts=len(runs), wins=sum(r["finish"] == 1 for r in runs), seconds=sum(r["finish"] == 2 for r in runs),
                   thirds=sum(r["finish"] == 3 for r in runs))
        car["others"] = car["starts"] - car["wins"] - car["seconds"] - car["thirds"]
        rid_s = str(no)
        detail.append(dict(runner_id=rid_s, horse_no=no, frame_no=x["frame_no"], horse_name=x["horse_name"], horse_id=x["horse_id"],
                           sex=x["sex"], age=x["age"], assigned_weight=x["assigned_weight"], jockey=x["jockey"], trainer=x["trainer"],
                           sire=ped.get("sire"), dam=ped.get("dam"), damsire=ped.get("damsire"), status=status, career_record=car,
                           recent_runs=runs[:4], win_odds=wo, popularity_rank=pop,
                           current_body_weight=bw[0] if bw else None,
                           current_body_weight_change=(None if not bw or bw[2] is None else (bw[2] if bw[1] != "-" else -bw[2])),
                           provider=PROVIDER))
        universe.append(dict(runner_id=rid_s, horse_no=no, frame_no=x["frame_no"], name=x["horse_name"], canonical_name=x["horse_name"],
                             age=x["age"], sex=x["sex"], assigned_weight=x["assigned_weight"], jockey=x["jockey"], status=status,
                             body_weight=detail[-1]["current_body_weight"], body_weight_change=detail[-1]["current_body_weight_change"],
                             source=PROVIDER))
        hist[rid_s] = dict(runner_id=rid_s, horse_name=x["horse_name"], run_count=len(runs), runs=runs, provider=PROVIDER,
                           pedigree=dict(sire=ped.get("sire"), dam=ped.get("dam"), damsire=ped.get("damsire"), source="JRAVAN-UM"))
        pj, pt = ks.get(x["jockey_code"]), ch.get(x["trainer_code"])
        persons[rid_s] = dict(current_jockey=x["jockey"], current_trainer=x["trainer"], jockey=pj, trainer=pt,
                              jockey_matched=bool(pj), trainer_matched=bool(pt), provider=PROVIDER)
        market.append(dict(runner_id=rid_s, horse_no=no, horse_name=x["horse_name"], win_odds=wo, popularity_rank=pop))
        if not ped:
            errors.append(f"JRAVAN_PEDIGREE_MISSING:{no}")
        if not pj or not pt:
            errors.append(f"JRAVAN_PERSON_MISSING:{no}")
    active = [u for u in universe if u["status"] == "ACTIVE"]
    training_raw = decode_records(recs.get("HC"), "HC") + decode_records(recs.get("WC"), "WC")
    if any(b[:2] not in (b"HC", b"WC") for b in training_raw):
        raise JravanSourceError("JRAVAN_TRAINING_RECORD_TYPE")
    if len(active) < 2:
        raise JravanSourceError("JRAVAN_ACTIVE_RUNNERS_INSUFFICIENT")
    series, why = aki_external_series(o1, [p[1] for p in o1_pairs], we, d8, ra["surface"], ra["going"],
                                      {u["runner_id"] for u in active}, collected)
    aki_status = dict(profile=AKI_EXTERNAL_PROFILE, target_interval_seconds=AKI_TARGET_INTERVAL_SECONDS,
                      status="PASS" if series else "UNAVAILABLE", reason=why)
    if series:
        aki_status.update(observation_count=len(series),
                          interval_seconds=(_ts(series[-1]["observed_at"]) - _ts(series[0]["observed_at"])).total_seconds())
    ven_id, ven_name = VENUE[ra["key"][8:10]]
    ctx = dict(profile=PROFILE + "-RACE-CONTEXT", race_date=d10, race_no=int(ra["key"][14:16]), venue_id=ven_id, venue_name=ven_name,
               surface=ra["surface"], distance_m=ra["distance_m"], going=ra["going"], weather=ra["weather"], race_class=ra["race_class"],
               weight_rule=ra["weight_rule"], meeting_no=ra["meeting_no"], meeting_day=ra["meeting_day"],
               scheduled_post_at=post.isoformat(), start_time=f"{post:%H:%M}", context_source="JRAVAN-RA", official=False)
    ctx["sha256"] = sha_obj(ctx)
    fetched = bundle["collected_at"]
    sources = [_source_entry(k, decode_records(recs.get(k), k), fetched, cutoff)
               for k in ("RA", "SE", "O1", "WH", "AV", "WE", "PAST_RA", "PAST_SE", "UM", "KS", "CH", "HC", "WC", "JC", "TC", "SD_RA", "SD_SE") if recs.get(k)]

    def comp(profile, **kw):
        c = dict(profile=profile, provider=PROVIDER, official=False, production_fact_authority=True, errors=[], **kw)
        c["sha256"] = sha_obj({k: v for k, v in c.items() if k != "sha256"})
        return c
    uni = comp(PROFILE + "-RUNNER-UNIVERSE", runner_count=len(universe), runners=universe, universe_type="DECLARED")
    uni["runner_universe_sha256"] = sha_obj(universe)
    act_uni = uni
    if rev_num(rev) >= 3:
        act_uni = comp(PROFILE + "-RUNNER-UNIVERSE", runner_count=len(active), runners=active, universe_type="ACTIVE")
        act_uni["runner_universe_sha256"] = sha_obj(active)
    art = dict(schema="KM-JRA-SOURCE-ARTIFACT-v1", profile=PROFILE, family_id="JRA", race_id=rid, provider=PROVIDER,
               prediction_cutoff=prediction_cutoff, source_freeze_at=fetched, knowledge_cutoff=prediction_cutoff,
               source_race_context=dict(family_id="JRA", race_date=d10, race_no=ctx["race_no"], venue_id=ven_id),
               jra_race_context=ctx, jra_race_context_sha256=ctx["sha256"],
               jra_official_race_card_detail=comp(PROFILE + "-CARD", runner_count=len(detail), runners=detail, race_context=None,
                                                  race_environment=dict(weather=ra["weather"], going=ra["going"], going_surface=ra["surface"])),
               jra_official_horse_history=comp(PROFILE + "-HISTORY", runner_count=len(hist), runners=hist, status="PASS"),
               jra_official_person_stats=comp(PROFILE + "-PERSON", runner_count=len(persons), runners=persons, status="PASS"),
               jra_official_market_observation=comp(PROFILE + "-MARKET", runner_count=len(market), observed_runner_count=len(market),
                                                    runners=market, captured_at=fetched, announced=(o1[-1]["announced"] if o1 else None),
                                                    observation_only=True, status="PASS" if o1 else "NOT_OBSERVED"),
               official_runner_universe=act_uni, jra_official_runner_universe=act_uni, jra_declared_runner_universe=uni,
               aki_external_observation_status=aki_status,
               sources=sources, errors=errors, warnings=list(se_warnings) + person_warnings, conflicts=[], stale_sources=[], post_cutoff_sources=[],
               missing_required_sources=[], jma_weather_required=False,
               jravan_provenance=dict(provider=PROVIDER, jvlink=bundle.get("jvlink_version"), adapter=PROFILE,
                                      collected_at=fetched, record_counts={k: len(v) for k, v in recs.items() if v},
                                      odds_announced=(o1[-1]["announced"] if o1 else None),
                                      weight_announced=(wh[-1]["announced"] if wh else None)))
    if rev != "R1":
        art["jravan_provenance"]["adapter_revision"] = rev
    if rev_num(rev) >= 5:
        art["jravan_provenance"]["person_master_same_made_conflicts"] = person_conflicts
    if rev_num(rev) >= EQUIPMENT_MIN_REVISION:
        art["jra_official_equipment_declarations"] = equipment_declarations_from_se(today, [u["horse_no"] for u in active], comp)
        art["jra_official_equipment_declarations_sha256"] = art["jra_official_equipment_declarations"]["sha256"]
    if series:
        # Current Authority R56：AKI コンパイラは観測の権限が SOURCE の提供元と一致するものだけを受け付ける
        # （JRA-VAN の SOURCE では JRAVAN_DATALAB の O1 だけ）。署名前のこの段階で SOURCE に含める。
        art["aki_external_observations"] = series
        art["aki_external_observations_sha256"] = sha_obj(series)
    sd_ra, sd_se = decode_records(recs.get("SD_RA"), "SD_RA"), decode_records(recs.get("SD_SE"), "SD_SE")
    if sd_ra or sd_se:
        sd = same_day_results(sd_ra, sd_se, ra)
        art["jra_official_same_day_results"] = sd
        art["jra_official_same_day_results_sha256"] = sd["sha256"]
    if changes["jockey"] or changes["post_time"]:
        art["jravan_changes"] = dict(profile=PROFILE + "-CHANGES", provider=PROVIDER, **changes)
        art["jravan_changes_sha256"] = sha_obj(art["jravan_changes"])
    if training_raw:
        # 調教（坂路 HC・ウッド WC）：観測として SOURCE に残すが、指数（workout_speed）にはまだ渡さない。
        # 登録済みの帯（JRA-WORKOUT-FINAL1F-BAND-v1）は「最終追い切り」の終い 1F を前提にしている。JRA-VAN の HC/WC は
        # 追い切り以外（軽めの調整）も含み、「最新の 1 本」を選ぶと前提と違う値になる（2026-12-06 の確認で 465 頭中 302 頭が CAUTION）。
        # 追い切りの選定規則を登録するまで、正式計算の入力にしない（式・規則の無断変更をしない）。
        hid = {d["runner_id"]: d["horse_id"] for d in detail}
        rc = training_workout(training_raw, d8, [dict(u, horse_id=hid[u["runner_id"]]) for u in universe])
        rc.update(status="OBSERVATION_ONLY", production_fact_authority=False,
                  hold_reason="WORKOUT_SELECTION_RULE_NOT_REGISTERED（追い切りの選定規則が未登録）")
        art["jravan_training_observation"] = rc
        art["jravan_training_observation_sha256"] = sha_obj(rc)
        ids = bundle.get("keibabook_final_workouts")
        if ids is not None:
            # 候補 B（正式登録 KM-JRA-WORKOUT-JRAVAN-MATCHED-FINAL-v1）：照合できた馬だけ既存の workout_speed の入力になる
            nm = {d["runner_id"]: d["horse_name"] for d in detail}
            mf = matched_final_workouts(training_raw, ids, d8, cutoff,
                                        [dict(u, horse_id=hid[u["runner_id"]], horse_name=nm[u["runner_id"]]) for u in universe],
                                        freeze=collected, revision=rev)
            art["jra_registered_common"] = mf
            art["jra_registered_common_sha256"] = sha_obj(mf)
            art["keibabook_final_workouts"] = ids   # 再生成用（識別情報のみ：日付・コース・時計・出所。本文は持たない）
    for k in ("jra_official_race_card_detail", "jra_official_horse_history", "jra_official_person_stats",
              "jra_official_market_observation", "official_runner_universe", "jra_official_runner_universe", "jra_declared_runner_universe"):
        art[k + "_sha256"] = art[k]["sha256"]
    art["formal_ready"] = not any(e.startswith(("JRAVAN_PERSON_MISSING", "JRAVAN_JOCKEY_UNDECIDED")) for e in errors)
    raw_bundle = [{"source_id": s["source_id"], "raw_sha256": s["raw_sha256"], "snapshot_sha256": s["snapshot_sha256"],
                   "fetched_at": s["fetched_at"]} for s in sources]
    art["raw_source_bundle_sha256"] = sha_obj(raw_bundle)
    art["source_snapshot_sha256"] = sha_obj({k: v for k, v in art.items() if k != "source_snapshot_sha256"})
    return art


def verify_artifact_raw(art: Dict[str, Any], notes: List[str] | None = None) -> Tuple[bool, List[str]]:
    """保存された元レコードだけから SOURCE を作り直し、署名対象の全項目が一致するかを確かめる。
    record_lengths を持たない旧形式は、出走馬（SE）の照合だけを行う（後方互換、2026-12-13 午前の記録）。
    notes（任意）：後から足した記録のみの警告系統を「足す前の作成版」として比べなかったときの記録（LATE_WARNING_FAMILIES）。"""
    errs: List[str] = []
    srcs = {s["source_id"]: s for s in art.get("sources") or []}
    try:
        if all(isinstance(s.get("record_lengths"), list) for s in srcs.values()) and srcs:
            records = {}
            for sid, s in srcs.items():
                blob = gzip.decompress(base64.b64decode(s["raw_gzip_b64"]))
                if hashlib.sha256(blob).hexdigest() != s["raw_sha256"]:
                    errs.append(f"RAW_HASH:{sid}")
                    continue
                if sum(s["record_lengths"]) != len(blob):
                    errs.append(f"RAW_LENGTHS:{sid}")
                    continue
                out, pos = [], 0
                for n in s["record_lengths"]:
                    r = blob[pos:pos + n]; pos += n
                    out.append({"b64": base64.b64encode(r).decode(), "sha256": hashlib.sha256(r).hexdigest()})
                records[sid.replace("JRAVAN-", "", 1)] = out
            if errs:
                return False, errs
            prov = art.get("jravan_provenance") or {}
            bundle = {"race_id": art["race_id"], "collected_at": art["source_freeze_at"], "records": records,
                      "jvlink_version": prov.get("jvlink")}
            if "keibabook_final_workouts" in art:
                bundle["keibabook_final_workouts"] = art["keibabook_final_workouts"]
            rebuilt = build_artifact(bundle, art["prediction_cutoff"], prov.get("adapter_revision") or "R1")
            def strip_gzip(src):   # gzip の圧縮バイトは Python の版でヘッダ（OS 欄）が変わる。中身は raw_sha256 で照合済み
                return [{k: v for k, v in x.items() if k != "raw_gzip_b64"} for x in src or []]
            for k, v in rebuilt.items():
                if k in ("errors", "formal_ready", "source_snapshot_sha256"):
                    continue
                if k == "sources":
                    if strip_gzip(art.get(k)) != strip_gzip(v):
                        errs.append("REGENERATION_MISMATCH:sources")
                    continue
                if k == "warnings":
                    stored = list(art.get(k) or [])
                    have = {_warning_family(w) for w in stored}
                    absent = sorted({_warning_family(w) for w in v or []} & (set(LATE_WARNING_FAMILIES) - have))
                    if absent:
                        v = [w for w in v if _warning_family(w) not in absent]
                        if notes is not None:
                            notes.extend(f"REGENERATION_LATE_WARNING_FAMILY_ABSENT:{f}" for f in absent)
                    if stored != v:
                        errs.append(f"REGENERATION_MISMATCH:{k}")
                    continue
                if art.get(k) != v:
                    errs.append(f"REGENERATION_MISMATCH:{k}")
            if [e for e in rebuilt.get("errors") or []] != [e for e in art.get("errors") or [] if not e.startswith(("REGENERATION_", "RAW_"))]:
                errs.append("REGENERATION_MISMATCH:errors")
            return (not errs), errs
        se = gzip.decompress(base64.b64decode(srcs["JRAVAN-SE"]["raw_gzip_b64"]))
        if hashlib.sha256(se).hexdigest() != srcs["JRAVAN-SE"]["raw_sha256"]:
            errs.append("SE_RAW_HASH")
        n = srcs["JRAVAN-SE"].get("record_length") or 555
        rows = [parse_se(se[i:i + n]) for i in range(0, len(se), n) if se[i:i + 2] == b"SE"]
        card = {r["horse_no"]: r for r in art["jra_official_race_card_detail"]["runners"]}
        for r in rows:
            c = card.get(r["horse_no"])
            if not c or c["horse_id"] != r["horse_id"] or c["assigned_weight"] != r["assigned_weight"]:
                errs.append(f"SE_REPARSE_MISMATCH:{r['horse_no']}")
        errs.append("LEGACY_PARTIAL_REPARSE_ONLY")
    except Exception as e:  # noqa: BLE001
        errs.append(f"RAW_REPARSE_ERROR:{type(e).__name__}:{str(e)[:120]}")
    return (not errs), errs
