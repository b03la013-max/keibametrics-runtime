"""B6 調教の縦比較（evidence only）— synthetic pages, no Keibabook data."""
import gzip
import json

from runtime.local_autopilot import training_vertical as tv


def test_parse_prev_and_current():
    p = tv.parse_detail('(前回)10/24 大井外 良馬なり52.937.6 11/12 大井外 重強め51.537.9')
    assert p['prev']['course'] == '大井外' and p['prev']['splits'] == [52.9, 37.6]
    assert [w['intensity'] for w in p['cur']] == ['強め']
    assert p['cur'][0]['last'] == 37.9


def test_parse_three_splits_partner_and_slope():
    p = tv.parse_detail('(前回)10/25 大井外 重一杯69.052.938.4 11/11 大井外 重馬なり69.553.238.9ムーン（3歳）一杯の外1.1秒遅れ')
    assert p['prev']['splits'] == [69.0, 52.9, 38.4]
    assert p['cur'][0]['splits'] == [69.5, 53.2, 38.9]
    s = tv.parse_detail('(前回)10/24 小林坂 良馬なり24.311.7 11/12 小林坂 良馬なり24.412.1')
    assert s['cur'][0]['splits'] == [24.4, 12.1]


def test_no_prev_or_no_work():
    assert tv.parse_detail('(前回)  中間軽め') == {'prev': None, 'cur': []}
    assert tv.compare(tv.parse_detail('(前回)  中間軽め'))['tv_reason'] == 'NO_CURRENT_WORK'
    c = tv.compare(tv.parse_detail('11/12 大井外 重強め51.537.9'))
    assert c['tv_code'] == 'NA' and c['tv_reason'] == 'NO_PREV_WORK'


def test_compare_codes():
    up = tv.compare(tv.parse_detail('(前回)10/24 大井外 良強め52.938.6 11/12 大井外 重強め51.537.9'))
    assert up['tv_code'] == 'UP' and up['tv_basis'] == 'SAME_COURSE_SAME_INTENSITY' and up['tv_d_last'] == -0.7
    down = tv.compare(tv.parse_detail('(前回)10/24 大井外 良一杯52.937.0 11/12 大井外 重馬なり54.038.0'))
    assert down['tv_code'] == 'DOWN' and down['tv_basis'] == 'SAME_COURSE'
    flat = tv.compare(tv.parse_detail('(前回)10/24 大井外 良馬なり52.937.6 11/12 大井外 重馬なり52.937.8'))
    assert flat['tv_code'] == 'FLAT'
    moved = tv.compare(tv.parse_detail('(前回)10/24 小林坂 良馬なり24.311.7 11/12 大井外 重馬なり52.937.8'))
    assert moved['tv_code'] == 'NA' and moved['tv_reason'] == 'COURSE_CHANGED'


def test_self_best_uses_history_same_course():
    hist = tv.parse_detail('(前回)9/1 大井外 良強め52.036.9')['prev'],
    c = tv.compare(tv.parse_detail('(前回)10/24 大井外 良馬なり52.937.6 11/12 大井外 重強め51.537.2'), hist)
    assert c['tv_self_best'] is False and c['tv_self_best_gap'] == 0.3
    c2 = tv.compare(tv.parse_detail('(前回)10/24 大井外 良馬なり52.937.6 11/12 大井外 重強め51.536.5'), hist)
    assert c2['tv_self_best'] is True


def _page(rows):
    tables = []
    for no, name, det in rows:
        tables.append({'cls': 'default cyokyo', 'rows': [['1', str(no), name, '短評', '→'], [det]]})
    return {'調教': {'tables': tables}}


def test_build_and_measure(tmp_path):
    priv = tmp_path / 'priv'
    for day, det_a in (('2026-11-20', '(前回)10/24 大井外 良強め52.037.0 11/18 大井外 良強め52.537.5'),
                       ('2026-12-01', '(前回)11/18 大井外 良強め52.537.5 11/29 大井外 良強め51.036.4')):
        d = priv / 'local' / day
        d.mkdir(parents=True)
        doc = {'races': [{'venue': '大井', 'race_no': 1, 'pages': _page([
            (1, 'アルファ', det_a), (2, 'ベータ', '(前回)10/24 大井外 良強め52.037.0 11/29 大井外 良強め53.538.0')])}]}
        (d / 'keibabook_pages_0900.json.gz').write_bytes(gzip.compress(json.dumps(doc, ensure_ascii=False).encode()))
        (d / 'keibabook_pages_PD1500.json.gz').write_bytes(gzip.compress(b'{"races": []}'))
    codes = tv.build(priv)
    assert set(codes) == {'2026-11-20', '2026-12-01'}
    a = codes['2026-12-01']['大井|1']['1']
    assert a['tv_code'] == 'UP' and a['tv_self_best'] is True      # 36.4 beats 37.0 seen on 11/20
    assert codes['2026-12-01']['大井|1']['2']['tv_code'] == 'DOWN'
    assert codes['2026-12-01']['大井|1']['1']['tv_day_fastest_gap'] == 0.0
    assert codes['2026-12-01']['大井|1']['2']['tv_day_fastest_gap'] == 2.5
    data = tmp_path / 'data' / 'output' / '2026-12-01'
    data.mkdir(parents=True)
    (data / 'OHI_01.json').write_text(json.dumps({'race': {'venue_name': '大井', 'race_no': 1}, 'prediction': {
        'ranking': [{'no': 1, 'win': 2.0, 'TRI': 59.0}, {'no': 2, 'win': 2.0, 'TRI': 52.0}]}}))
    (data / 'OHI_01.result.json').write_text(json.dumps({'order': [1, 2]}))
    rows = {(r['group'], r['code']): r for r in tv.measure(codes, tmp_path / 'data')}
    assert rows[('ALL', 'UP')]['win'] == 1 and rows[('ALL', 'UP')]['win_ae_market'] == 2.0
    assert rows[('ALL', 'DOWN')]['win'] == 0 and rows[('TRI_S', 'UP')]['n'] == 1


def test_never_touches_engine():
    src = open(tv.__file__, encoding='utf-8').read()
    assert 'import engine' not in src and 'from runtime.local_autopilot import engine' not in src
    assert tv.PROFILE.startswith('KM-LOCAL-TRAINING-VERTICAL-v1')
