"""P0 (2026-12-29 反省会)：9〜12R でキンタロー・競馬ブックが日単位で空になり参考扱いになったが、発走前に警告が出ず原因も追えなかった。
欠けた情報源をレースの記録に残し、収集ファイルの有無（バイト数だけ）を記録し、収集先が設定された環境では1日1回警告する。"""
import json
import os
import sys
from datetime import timedelta, datetime

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
sys.path.insert(0, os.path.dirname(__file__))
import run  # noqa: E402
from test_banei_v4_autopilot import FakeReader  # noqa: E402


def test_feed_file_audit_reports_sizes_only(tmp_path):
    d = tmp_path / '2026-12-29'
    d.mkdir()
    (d / 'sbo.json').write_text('{"9": {"table": []}}')
    a = run.feed_file_audit(str(tmp_path), '2026-12-29')
    assert a['dir_exists'] is True and a['kintaro'] is None and a['keibabook'] is None and a['sbo'] > 0
    b = run.feed_file_audit(str(tmp_path), '2026-12-30', str(tmp_path / 'nar'))
    assert b['dir_exists'] is False and b['kintaro'] is None and b['nar_dir_exists'] is False
    assert run.feed_file_audit(None, '2026-12-29')['dir_exists'] is False
    (tmp_path / 'nar').mkdir()
    assert run.feed_file_audit(str(tmp_path), '2026-12-29', str(tmp_path / 'nar'))['nar_dir_exists'] is True


def test_message_names_feeds_and_file_state():
    r = {'no': 9, 'post': '2026-12-29T18:25:00+09:00'}
    m = run.feed_missing_message(r, 1, ['kintaro', 'keibabook'], {'dir_exists': True, 'kintaro': None, 'keibabook': None, 'sbo': 120})
    assert '9R（18:25発走、初版）' in m and 'キンタロー・競馬ブック' in m and 'kintaro=なし' in m and 'sbo=120B' in m
    assert '日付フォルダがありません' in run.feed_missing_message(r, 2, ['kintaro'], {'dir_exists': False})
    # 12/29 の型：収集ファイルも NAR 台帳も無い（GitHub のランナー）→ Mac 以外で動いている可能性を知らせる
    m2 = run.feed_missing_message(r, 1, ['kintaro', 'keibabook', 'nar_history'],
                                  {'dir_exists': False, 'nar_dir_exists': False, 'runner': 'GitHub Actions 1'})
    assert 'NAR の過去成績' in m2 and 'Mac 以外のランナー' in m2 and 'ランナー GitHub Actions 1' in m2 and 'NAR 台帳のフォルダ なし' in m2


def _predict(tmp_path, monkeypatch, feed_dir):
    day = '2026-11-21'
    out = tmp_path / day
    out.mkdir()
    rd = FakeReader(day)
    q = run.discover(rd, day, out)
    post = datetime.fromisoformat(q['races']['01']['post'])
    monkeypatch.setattr(run, 'now_jst', lambda: post - timedelta(minutes=20))
    posted = []
    monkeypatch.setattr(run, 'post_issue_comment', lambda issue, body: posted.append(body) or {'html_url': 'u'})
    if feed_dir:
        monkeypatch.setenv('KM_BAN_FEED_DIR', str(feed_dir))
        monkeypatch.setenv('KM_BAN_DELIVERY_ISSUE', '1')
    else:
        monkeypatch.delenv('KM_BAN_FEED_DIR', raising=False)
    q = run.tick(day, out, rd, {})
    return q, out, posted


def test_missing_feeds_are_recorded_and_alerted_once(tmp_path, monkeypatch):
    fd = tmp_path / 'feed'
    (fd / '2026-11-21').mkdir(parents=True)
    q, out, posted = _predict(tmp_path, monkeypatch, fd)
    rec = json.loads((out / 'R01.json').read_text())
    assert 'kintaro' in rec['feed_missing'] and 'keibabook' in rec['feed_missing']
    assert 'nar_history' in rec['feed_missing']                         # 過去成績が全頭ゼロ（試験の空の台帳）
    assert rec['feed_files']['dir_exists'] is True and rec['feed_files']['kintaro'] is None
    assert rec['tickets']['formality'] == 'REFERENCE-RENDERED'          # 判定は従来どおり（本番の規則は不変）
    tags = [k for k in q.get('alerts', {}) if k.startswith('FEED_MISSING:')]
    assert len(tags) == 1
    assert 'FEED_MISSING 01 rev1' in (out / 'autopilot_log.txt').read_text()
    assert sum('FEED_MISSING' in b.get('body', '') for b in posted) == 1
    # 同じ欠落の2回目は通知しない
    assert run.alert(q, out, 'FEED_MISSING', tags[0].split(':', 1)[1], 'x') is False


def test_no_alert_without_feed_dir_configuration(tmp_path, monkeypatch):
    q, out, posted = _predict(tmp_path, monkeypatch, None)
    rec = json.loads((out / 'R01.json').read_text())
    assert rec['feed_missing']                                              # 記録は残る
    assert not any(k.startswith('FEED_MISSING') for k in q.get('alerts', {}))
