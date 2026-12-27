"""Drive 精読 HQ3_LOCAL_CP036 P0（2026-12-27）の接続：改訂版（formal/rev2）の結果票を学習の読取が拾わない件数の記録（架空ファイルのみ、読取・署名・券面は不変）。"""
import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

from runtime.local_autopilot import daily_audit, formal_rakuten as fr

JST = timezone(timedelta(hours=9))


def _receipt(path: Path, rid: str, t: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({'receipt': {'status': 'PASS'}, 'receipt_sha256': 'a' * 64,
                                'artifact': {'review_completed_at': t,
                                             'automatic_next_race_learning_state': {'race_id': rid, 'state_id': rid + '-S', 'sha256': 'b' * 64}}}))


def _tree(tmp_path):
    d1 = tmp_path / '2026-12-22'
    _receipt(d1 / 'formal' / 'KNZ_09.result_receipt.json', 'KNZ09', '2026-12-22T15:00:00+09:00')
    _receipt(d1 / 'formal' / 'rev2' / 'KNZ_09.result_receipt.json', 'KNZ09R2', '2026-12-22T15:01:00+09:00')
    _receipt(d1 / 'formal' / 'rev2' / 'NGY_01.result_receipt.json', 'NGY01R2', '2026-12-22T11:00:00+09:00')
    _receipt(d1 / 'formal' / 'rev2_shadow' / 'SND_01.result_receipt.json', 'SND01', '2026-12-22T11:00:00+09:00')
    _receipt(tmp_path / '2026-12-27' / 'formal' / 'rev2' / 'MIZ_01.result_receipt.json', 'MIZ01', '2026-12-27T11:00:00+09:00')
    return d1


def test_counts_rev2_receipts_not_read(tmp_path):
    d1 = _tree(tmp_path)
    a = fr.learning_reader_audit(d1, until='2026-12-22')
    assert (a['rev2_receipts'], a['root_read_instead'], a['not_read']) == (2, 1, 1)
    assert {(x['race'], x['reader']) for x in a['races']} == {('KNZ_09', 'root_read_instead'), ('NGY_01', 'not_read')}
    assert fr.learning_reader_audit(d1)['rev2_receipts'] == 3          # without a cut-off every day counts
    assert fr.learning_reader_audit(None)['rev2_receipts'] == 0


def test_reader_itself_unchanged(tmp_path):
    d1 = _tree(tmp_path)
    st = fr.prior_learning_states(tmp_path / '2026-12-23', 'X', datetime(2026, 12, 23, 10, tzinfo=JST))
    assert [s['race_id'] for s in st] == ['KNZ09']                    # still the root receipt only (record-only connection)


def test_daily_audit_records_it(tmp_path):
    d1 = _tree(tmp_path)
    a = daily_audit.audit(d1, races={})
    assert a['learning_reader_audit']['not_read'] == 1 and a['evidence_only'] is True
