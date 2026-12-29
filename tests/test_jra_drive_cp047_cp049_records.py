"""Drive 精読 2026-12-27 22時台（中央版）：Astra HQ3_JRA_CP047 / CP049 の記録保全 2件（NON-PRODUCTION, 記録のみ）。

n496 (CP047 J52): KAG 統治 day(root, date) が root の前回記録を読みながら、書込みはモジュール側 OUT だった
                  → 読み書きを同じ場所にする（試験の別ルートが実行中チェックアウトの記録を書き換えない）。
                  回帰試験は tests/test_jra_drive_cp045_cp046_records.py の末尾2件（Astra j52.scratch.patch）。
n497 (CP049 J54): 配信台帳 build が当日診断だけの再実行で既存の競走行・時刻・投稿数を上書きして消せた
                  → 書込み前に前回記録と照合し、失われる証拠があれば例外（DELIVERY_LEDGER_FAILED、記録は残す）。
予測・指数・券面・資金・本番の採否には影響しない。
"""
import copy
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "runtime/analysis"))
import jra_delivery_ledger as L  # noqa: E402

DATE = "2026-12-27"
RID = "KM-JRA-SYN-20261227-R03"


def _ledger(races):
    return {"profile": "KM-JRA-DELIVERY-LEDGER-v1", "race_date": DATE, "record_only": True,
            "production_effect": "NONE", "issue": "x/y#1",
            "summary": {"races": len(races), "device_receipt_verified": 0}, "races": races}


def _row(**kw):
    r = {"race_id": RID, "venue": "TEST", "race_no": 3, "post": "2026-12-27T14:00:00+09:00",
         "state": "SYNTHETIC", "final_saved": {"status": "PRE_POST", "at": "2026-12-27T04:50:00+00:00"},
         "issue_posted": {"status": "PRE_POST", "at": "2026-12-27T04:55:00+00:00"}, "issue_post_count": 1,
         "assisted_sent": {"status": "NO"}, "device_receipt": "UNVERIFIED"}
    r.update(kw)
    return r


def _diag():
    return {"race_id": DATE + ":ALL", "venue": None, "race_no": None, "post": None,
            "state": "OFFICIAL_DAY_PLAN_UNAVAILABLE", "final_saved": {"status": "NO"},
            "issue_posted": {"status": "NO"}, "issue_post_count": 0, "assisted_sent": {"status": "NO"},
            "device_receipt": "UNVERIFIED"}


def _write(tmp, obj):
    p = tmp / f"{DATE}.json"
    p.write_text(json.dumps(obj))
    return p


def test_identical_rerun_passes(tmp_path):
    old = _ledger([_row()])
    L._preserve_ledger(_write(tmp_path, old), copy.deepcopy(old))


def test_diagnostic_only_rerun_cannot_erase_races(tmp_path):
    p = _write(tmp_path, _ledger([_row()]))
    with pytest.raises(ValueError, match="coverage regression"):
        L._preserve_ledger(p, _ledger([_diag()]))


@pytest.mark.parametrize("change,msg", [
    ({"issue_post_count": 0}, "post count regression"),
    ({"final_saved": {"status": "NO"}}, "evidence regression"),
    ({"post": "2026-12-27T14:10:00+09:00"}, "event time changed"),
])
def test_lost_evidence_is_refused(tmp_path, change, msg):
    p = _write(tmp_path, _ledger([_row()]))
    with pytest.raises(ValueError, match=msg):
        L._preserve_ledger(p, _ledger([_row(**change)]))


def test_old_day_diagnostic_may_be_replaced_by_races(tmp_path):
    p = _write(tmp_path, _ledger([_diag()]))
    L._preserve_ledger(p, _ledger([_row()]))


def test_missing_previous_is_free(tmp_path):
    L._preserve_ledger(tmp_path / f"{DATE}.json", _ledger([_diag()]))


def test_existing_ledgers_pass_self_check():
    n = 0
    for p in sorted((ROOT / "runtime/jra_delivery_ledger").glob("2026-*.json")):
        if p.stem.endswith("_assisted"):
            continue
        L._preserve_ledger(p, json.loads(p.read_text()))
        n += 1
    assert n > 0
