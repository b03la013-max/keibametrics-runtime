"""krs_discrimination: delivered revision's receipt and result.non_starters dropped (ChatGPT 司令部20 12/11 P0-03, 船橋11R)."""
import json

from runtime.local_autopilot import krs_discrimination as kd


def _receipt(ssr):
    return {'artifact': {'raw_output': {'summary': [{'horse_no': h, 'SSR-W': v} for h, v in ssr.items()]}}}


def test_non_starter_dropped_before_ranking():
    o = kd.race_measure({8: 0.64, 4: 0.16, 7: 0.08}, order=[4, 3, 7], non_starters=[8])
    assert o['excluded_non_starters'] == [8]
    assert o['top1'] == 4 and o['winner_ssr_rank'] == 1 and o['krs_top_won'] is True
    assert o['runners'] == 2 and o['gap'] == 0.08


def test_no_non_starters_is_unchanged():
    o = kd.race_measure({1: 0.5, 2: 0.3}, order=[2, 1])
    assert o['excluded_non_starters'] == [] and o['winner_ssr_rank'] == 2


def test_day_uses_delivered_rev2_receipt(tmp_path):
    d = tmp_path / '2026-12-11'
    (d / 'formal' / 'rev2').mkdir(parents=True)
    (d / 'formal' / 'FNB_11.krs_run_receipt.json').write_text(json.dumps(_receipt({8: 0.64, 4: 0.16, 7: 0.08})))
    (d / 'formal' / 'rev2' / 'FNB_11.krs_run_receipt.json').write_text(json.dumps(_receipt({4: 0.40, 7: 0.20})))
    (d / 'formal' / 'rev2' / 'FNB_11.summary.json').write_text(json.dumps({'status': 'SIGNED_FINAL'}))
    (d / 'queue.json').write_text(json.dumps({'races': {'FNB_11': {'formal': True, 'formal_effective': 'rev2'}}}))
    (d / 'FNB_11.result.json').write_text(json.dumps({'order': [4, 3, 7], 'non_starters': [8]}))
    o = kd.write_daily(d)
    r = o['races'][0]
    assert r['receipt_revision'] == 2 and r['top1'] == 4 and r['winner_ssr_rank'] == 1 and r['gap'] == 0.2
    assert o['production_effect'].startswith('NONE')


def test_day_rev1_receipt_still_drops_scratched(tmp_path):
    d = tmp_path / '2026-12-11'
    (d / 'formal').mkdir(parents=True)
    (d / 'formal' / 'FNB_06.krs_run_receipt.json').write_text(json.dumps(_receipt({10: 0.5, 2: 0.3, 4: 0.1})))
    (d / 'queue.json').write_text(json.dumps({'races': {'FNB_06': {'formal': True}}}))
    (d / 'FNB_06.result.json').write_text(json.dumps({'order': [2, 4], 'non_starters': [10]}))
    o = kd.write_daily(d)
    r = o['races'][0]
    assert r['receipt_revision'] == 1 and r['excluded_non_starters'] == [10] and r['krs_top_won'] is True
    assert '除外10' in (d / 'review' / 'krs_discrimination.md').read_text()
