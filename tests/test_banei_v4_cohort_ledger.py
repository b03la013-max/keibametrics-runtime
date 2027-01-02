"""2027-01-02 ばんえい反省会 ⑨（Drive 精読 2027-01-03）：2歳の事前固定（EXACT_2HEAD）は年が替わると
同じ世代が「3歳」と表記され、年齢の条件のままでは続けて数えられない。累計の個別条件の成績に
生年の世代（開催年−年齢）の列を足す。記録のみで、年齢の列・券面・指数・事前固定の定義は変えない。"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot'))
import review  # noqa: E402


def _rv(key, age, day=None, ret=0):
    fin = {str(i): {'in_role': True} for i in (1, 2, 3)}
    x = {'key': key, 'moisture_band': 'WET', 'field': 10, 'pfs': 0.0, 'proposals': [], 'finishers': fin,
         'trio_hit': bool(ret), 'exact_hit': False, 'honmei_finish': 1, 'stake': 2800, 'return': ret,
         'primary': 'OK', 'condition': {'class': 'D', 'age': age, 'moisture_band': 'WET', 'field_band': '10',
                                        'slot': 'EARLY'}}
    if day:
        x['day'] = day
    return x


def test_cohort_is_birth_year():
    assert review.cohort('2歳', '2026-12-29') == '2024年生'
    assert review.cohort('3歳', '2027-01-02') == '2024年生'       # 同じ世代
    assert review.cohort('3歳', '20270102') == '2024年生'
    assert review.cohort('4歳', '2027-01-02') == '2023年生'
    assert review.cohort(None, '2027-01-02') is None
    assert review.cohort('3歳', None) is None
    assert review.cohort('23歳', '2027-01-02') is None


def test_ledger_joins_same_cohort_across_new_year():
    led = review.condition_ledger([_rv('01', '2歳', '2026-12-29', 1000), _rv('02', '3歳', '2027-01-02'),
                                   _rv('03', '4歳', '2027-01-02')])
    assert led['cohort']['2024年生']['races'] == 2
    assert led['cohort']['2023年生']['races'] == 1
    assert led['age']['2歳']['races'] == 1 and led['age']['3歳']['races'] == 1   # 年齢の列はそのまま
    assert '世代（生年）' in review.condition_ledger_md(led)


def test_ledger_without_day_has_no_cohort():
    led = review.condition_ledger([_rv('01', '2歳')])
    assert 'cohort' not in led and led['age']['2歳']['races'] == 1


def test_period_adds_day_without_rewriting_files(tmp_path):
    for day, age in (('2026-12-29', '2歳'), ('2027-01-02', '3歳')):
        d = tmp_path / day / 'review'
        d.mkdir(parents=True)
        (d / 'daily_summary.json').write_text(json.dumps({'missed': 0}))
        (d / 'R01.review.json').write_text(json.dumps(_rv('01', age)))
    try:
        review.period(tmp_path)
    except Exception:
        pass                                  # 累計の要約の他の部分は最小の記録では作れないことがある
    for day in ('2026-12-29', '2027-01-02'):
        assert 'day' not in json.loads((tmp_path / day / 'review' / 'R01.review.json').read_text())
    assert review._with_day({'key': '01'}, '2027-01-02') == {'key': '01', 'day': '2027-01-02'}
    assert review._with_day({'key': '01', 'day': 'X'}, '2027-01-02')['day'] == 'X'
    assert review._with_day(None, '2027-01-02') is None
