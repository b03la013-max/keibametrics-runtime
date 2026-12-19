"""FINAL 探索の年固定（KM-JRA-*-2026*）を外した回帰試験（Astra #758 の付随発見・年またぎ）。

2027 年のレースの FINAL が学習・再集計・凍結の探索から漏れないこと、日付 8 桁以外（試験・補助ファイル）を拾わないことを確かめる。
"""
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
FILES = [
    "runtime/analysis/jra_drive03_calibration.py",
    "runtime/analysis/jra_index_research.py",
    "runtime/analysis/jra_multi_primary_shadow.py",
    "runtime/analysis/jra_stat_model_shadow.py",
    "runtime/analysis/jra_zaiw_rebase_v12.py",
]
PAT = "KM-JRA-*-" + "[0-9]" * 8 + "-R*.json"


@pytest.mark.parametrize("rel", FILES)
def test_no_year_fixed_glob(rel):
    s = (ROOT / rel).read_text(encoding="utf-8")
    assert "-2026*" not in s and '"2026*"' not in s


def test_pattern_matches_across_years(tmp_path):
    names = ["KM-JRA-NKY-20261227-R11.json", "KM-JRA-NKY-20270105-R11.json", "KM-JRA-KYO-20270110-R01.json",
             "KM-JRA-NKY-2026122-R11.json", "KM-JRA-NKY-20261227-R11.tmp.json.bak", "KM-JRA-NKY-TEST-R11.json"]
    for n in names:
        (tmp_path / n).write_text("{}")
    got = sorted(p.name for p in tmp_path.glob(PAT))
    assert got == ["KM-JRA-KYO-20270110-R01.json", "KM-JRA-NKY-20261227-R11.json", "KM-JRA-NKY-20270105-R11.json"]
