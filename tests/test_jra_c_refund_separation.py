"""区分C（代替経路）の公開レース反省で、取消返還を払戻・的中に数えないこと（PFS-Coverage、司令部13 12/13 反省 P1）。"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / 'runtime' / 'jra_race_reviews'


def _c_records():
    for p in sorted(ROOT.glob('*/KM-JRA-*.json')):
        r = json.loads(p.read_text(encoding='utf-8'))
        if str(r.get('predictor', '')).startswith('C_ALT'):
            yield p, r


def test_refund_is_not_payout_or_hit():
    for p, r in _c_records():
        if r.get('refund'):
            assert r.get('hit') is False or r.get('payout'), p
            assert '返還円' not in (r.get('p1') or ''), p
            inv = r.get('effective_investment')
            assert inv == r['investment'] - r['refund'], p
            if r.get('pfs') is not None and inv:
                assert abs(r['pfs'] - 100.0 * r['payout'] / inv) < 0.1, p


def test_nky_20261213_r02_refund_only():
    r = json.loads((ROOT / '2026-12-13' / 'KM-JRA-NKY-20261213-R02.json').read_text(encoding='utf-8'))
    assert r['payout'] == 0 and r['refund'] == 300 and r['pfs'] == 0.0 and r['hit'] is False


def test_day_summary_c_pfs_excludes_refund():
    m = json.loads((ROOT / '2026-12-13' / '_day_summary.json').read_text(encoding='utf-8'))
    c = m['c_settlement']
    assert c['effective_investment'] == c['investment'] - c['refund']
    assert abs(c['pfs'] - round(100.0 * c['payout'] / c['effective_investment'], 2)) < 0.01
    assert c['gross_receipt'] == c['payout'] + c['refund']
