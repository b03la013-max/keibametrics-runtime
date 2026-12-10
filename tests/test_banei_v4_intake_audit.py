"""(d) 情報の取り込みの点検（2026-12-10）。生データはテストに入れず、件数と形だけを確かめる。"""
import json
import os
import sys
from pathlib import Path

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import intake  # noqa: E402


def _row(no, **kw):
    r = {'no': no, 'body_weight': 1000, 'load': 600, 'jockey': 'J', 'pop': no, 'bta_evidence': 'STABLE',
         'kintaro_picks': 1, 'fades_after_barrier': False, 'front_type': False, 'cci': 1.5, 'tm_marks': '◎',
         'sbo_rank': no}
    r.update(kw)
    return r


def _rec(rows, feeds=('kintaro', 'sbo', 'keibabook'), sbo=None, moisture=2.0):
    return {'race': {'no': 1}, 'moisture': moisture, 'feeds_present': list(feeds),
            'sbo': {'horses': len(rows)} if sbo is None else sbo, 'evaluation': {'rows': rows}}


def test_clean_race_is_ok():
    a = intake.audit_race(_rec([_row(1), _row(2), _row(3)]))
    assert a['ok'] and a['horses'] == 3 and a['scratched'] == 0
    assert all(v['ok'] for v in a['sources'].values()) and a['fields'] == {} and a['schema_absent'] == []


def test_missing_zero_bad_by_source():
    a = intake.audit_race(_rec([_row(1, body_weight=0), _row(2, jockey=None), _row(3, bta_evidence='X', tm_marks='abc')]))
    assert not a['ok']
    assert a['sources']['card'] == {'missing': 1, 'zero': 1, 'bad': 0, 'race_flags': [], 'ok': False}
    assert a['sources']['kintaro']['bad'] == 1 and a['sources']['keibabook']['bad'] == 1
    assert a['sources']['sbo']['ok']
    assert a['fields']['body_weight']['zero'] == 1 and a['fields']['jockey']['missing'] == 1


def test_schema_absent_is_not_a_failure():
    rows = [_row(1), _row(2)]
    for r in rows:
        del r['sbo_rank'], r['kintaro_picks']
    a = intake.audit_race(_rec(rows))
    assert a['ok'] and a['schema_absent'] == ['kintaro_picks', 'sbo_rank']


def test_all_blank_flags_and_feed_absent():
    rows = [_row(1, cci=0.0, tm_marks=''), _row(2, cci=0, tm_marks='')]
    a = intake.audit_race(_rec(rows, feeds=('kintaro', 'sbo')))
    f = a['sources']['keibabook']['race_flags']
    assert 'FEED_ABSENT' in f and 'ALL_BLANK:cci' in f and 'ALL_BLANK:tm_marks' in f
    one = intake.audit_race(_rec([_row(1, cci=0.0), _row(2)]))          # 1頭だけ 0 は正常
    assert one['sources']['keibabook']['ok']


def test_sbo_count_uses_card_numbers_with_scratch():
    rows = [_row(1), _row(3)]                                          # 2番が取消、出馬表は3頭
    assert intake.audit_race(_rec(rows, sbo={'horses': 3}))['sources']['sbo']['ok']
    a = intake.audit_race(_rec(rows, sbo={'horses': 4}))
    assert a['sources']['sbo']['race_flags'] == ['SBO_COUNT'] and a['scratched'] == 1
    assert intake.audit_race(_rec(rows, moisture=None))['race_flags'] == ['MOISTURE']


def test_private_fields_only_when_private():
    rows = [_row(1, idx=0, bsi=None, isv=1.0, barrier_mean_sec=30.0), _row(2, idx=50.0, bsi=40.0, isv=1.0, barrier_mean_sec='x')]
    assert intake.audit_race(_rec(rows))['ok']
    a = intake.audit_race(_rec(rows), private=True)
    assert a['private'] and a['fields']['idx']['zero'] == 1 and a['fields']['bsi']['missing'] == 1
    assert a['fields']['barrier_mean_sec']['bad'] == 1
    assert a['sources']['sbo']['zero'] == 1 and a['sources']['kintaro']['bad'] == 1


def test_audit_day_prefers_private_cache(tmp_path):
    day, cache = tmp_path / 'out' / '2026-12-12', tmp_path / 'cache' / '2026-12-12'
    day.mkdir(parents=True)
    cache.mkdir(parents=True)
    (day / 'R01.json').write_text(json.dumps(_rec([_row(1), _row(2)])))
    (day / 'R02.json').write_text(json.dumps(_rec([_row(1), _row(2)])))
    (day / 'R01.rev2.json').write_text(json.dumps(_rec([_row(1, jockey=None)])))     # 直前見直しは数えない
    (cache / 'R01.full.json').write_text(json.dumps(_rec([_row(1, idx=0, bsi=1, barrier_mean_sec=1, isv=1),
                                                          _row(2, idx=1, bsi=1, barrier_mean_sec=1, isv=1)])))
    a = intake.audit_day(day, cache)
    assert [x['private'] for x in a] == [True, False]
    s = intake.summarize(a)
    assert s['races'] == 2 and s['private_races'] == 1 and s['all_ok_races'] == 1
    assert s['sources']['sbo'] == {'ok_races': 1, 'missing': 0, 'zero': 1, 'bad': 0, 'race_flags': {}}
    md = intake.summary_md('2026-12-12', s)
    assert md.startswith('- 情報の取り込み（2026-12-12、2R・4頭・取消0、非公開キャッシュ 1R）：全馬成功 1R。')
    assert 'sbo 1/2R（欠け0・0 1・読み違い0）' in md and 'card 2/2R／' in md
    assert intake.summarize([]) is None and '記録なし' in intake.summary_md('d', None)
    assert intake.audit_race({'evaluation': {'rows': []}}) is None


def test_main_reads_cache_env(tmp_path, monkeypatch, capsys):
    out, cache = tmp_path / 'output_ban', tmp_path / 'c'
    (out / '2026-12-12').mkdir(parents=True)
    (out / '2026-12-12' / 'R01.json').write_text(json.dumps(_rec([_row(1), _row(2)])))
    (out / 'challenger_registry.json').write_text('{}')
    monkeypatch.setenv('KM_BAN_CACHE', str(cache))
    lines = intake.main([str(out)])
    assert len(lines) == 1 and '非公開キャッシュ 0R' in lines[0]
    (cache / '2026-12-12').mkdir(parents=True)
    (cache / '2026-12-12' / 'R01.full.json').write_text(json.dumps(_rec([_row(1, idx=1, bsi=1, barrier_mean_sec=1, isv=1)] * 2)))
    assert '非公開キャッシュ 1R' in intake.main([str(out), '2026-12-12'])[0]


@pytest.mark.skipif(not os.environ.get('KM_BAN_CACHE') or not os.environ.get('KM_BAN_OUT'),
                    reason='Mac の非公開キャッシュ（KM_BAN_CACHE）と output_ban（KM_BAN_OUT）があるときだけ')
def test_real_cache_latest_day_all_horses_read():
    """Mac で：直近の開催日の非公開キャッシュで、全情報源が全馬で読めている（欠け・0・読み違いが無い）。件数だけを見る。"""
    root = Path(os.environ['KM_BAN_OUT'])
    days = [p.name for p in sorted(root.iterdir()) if p.is_dir() and list(p.glob('R[0-9][0-9].json'))]
    d = days[-1]
    s = intake.summarize(intake.audit_day(root / d, intake.cache_dir_for(root, d)))
    assert s and s['private_races'] == s['races']
    for k in ('kintaro', 'keibabook', 'sbo'):
        v = s['sources'][k]
        assert v['zero'] == 0 and v['bad'] == 0, (d, k, v)                # 欠けは初出走でも起きるので件数を記録するだけ
        assert not [f for f in v['race_flags'] if f.startswith(('FEED_ABSENT', 'ALL_BLANK:kintaro'))], (d, k, v)
