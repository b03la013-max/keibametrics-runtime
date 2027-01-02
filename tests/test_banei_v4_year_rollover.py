"""年が変わっても開催日が研究・集計から抜けないこと（1/2：rev2_study が '2026-*' だけを読み、2027年の開催を黙って落とした）。"""
import json
import re
import sys
from pathlib import Path

BAN = Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'
sys.path.insert(0, str(BAN))
import rev2_study as S  # noqa: E402


def test_rev2_study_reads_every_year(tmp_path, monkeypatch):
    monkeypatch.setattr(S, 'race_row', lambda day, key, *a: (day, key))
    for day in ('2026-12-28', '2027-01-02', '2031-05-05'):
        (tmp_path / day / 'review').mkdir(parents=True)
        for p in ('R02.json', 'R02.rev2.json', 'review/R02.review.json'):
            (tmp_path / day / p).write_text(json.dumps({}))
    assert S.collect(tmp_path) == [('2026-12-28', '02'), ('2027-01-02', '02'), ('2031-05-05', '02')]


def test_no_year_is_hard_coded_in_file_patterns():
    bad = [f'{p.name}:{i}' for p in BAN.glob('*.py') for i, x in enumerate(p.read_text().splitlines(), 1)
           if re.search(r'glob\([^)]*20\d\d', x) or re.search(r"startswith\(['\"]20\d\d", x)]
    assert not bad, bad
