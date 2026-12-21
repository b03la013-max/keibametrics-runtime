"""DRIVE03 record-only calibration columns for JRA (NON-PRODUCTION research).

Source: Drive「KeibaMetrics_JRA_20261129_東京京都全24R_反省_PFS_KAG_複系_P0P1P2_司令部12_v1」
(file 1XlcEE3F…, 04_結果・検証・PFS/2026-11), read 2026-11-29 by the central Drive reading task.
Pre-registration: profiles/KM_JRA_FORWARD_OOS_PREREG_20261205_DRIVE03.json.

1. ASI_BAND_CALIBRATION (§8 P1 / 追補D 京都8R・東京9R「軸飛びリスク0の表示が未較正」)
   Bands the frozen AKI-JRA v2.1 ASI (<50 / 50-79 / >=80) and records, per band, how often the actual
   winner was in the formal W set, was Static rank 1, and whether the delivered tickets paid.
   Control ASI_BLIND_SAME_SIZE_CONTROL: the same races split into groups of the same sizes by field size
   (no ASI information). ASI is "calibrated" only if its W-capture spread beats the control's.
2. TRIO_BOX_COVERAGE (追補D 京都1R・2R・9R「BOX を名乗っても実組合せが狭い」)
   For every frozen multi-primary arm (runtime/jra_multi_primary/<date>/*.json) the nominal 三連複 combos of
   its columns vs the combos actually bought within the budget, and whether the actual top-3 set was
   nominal-but-not-bought (BOX_BUDGET_CUT). Record column only; no ticket changes.

Nothing here feeds Production (production_effect NONE). Rows from cards before the pre-registration's
first_eligible_card are reported as reference values (結果を知った上の参考値).
"""
import argparse, glob, itertools, json
from pathlib import Path

PROFILE = 'KM-JRA-DRIVE03-CALIBRATION-v1'
FIRST_ELIGIBLE = '20261205'
BANDS = ('ASI<50', 'ASI50-79', 'ASI>=80')


def asi_band(asi):
    if asi is None:
        return None
    a = float(asi)
    return 'ASI>=80' if a >= 80 else 'ASI50-79' if a >= 50 else 'ASI<50'


def _rate(xs):
    return round(sum(xs) / len(xs), 3) if xs else None


def _band_table(rows, key):
    out = {}
    for b in BANDS:
        g = [r for r in rows if key(r) == b]
        out[b] = {'races': len(g),
                  'winner_in_W': _rate([r['winner_in_W'] for r in g]),
                  'winner_static1': _rate([r['winner_static1'] for r in g]),
                  'paid': _rate([r['paid'] for r in g if r['invested']])}
    return out


def _spread(tbl):
    hi, lo = tbl['ASI>=80']['winner_in_W'], tbl['ASI<50']['winner_in_W']
    return None if hi is None or lo is None else round(hi - lo, 3)


def asi_calibration(rows: list) -> dict:
    """rows: dicts with ASI, field, winner_in_W, winner_static1, invested, paid."""
    rows = [r for r in rows if asi_band(r.get('ASI'))]
    cand = _band_table(rows, lambda r: asi_band(r['ASI']))
    # ASI-blind control: same group sizes, assigned by field size (large field -> "low" group).
    sizes = [cand[b]['races'] for b in BANDS]
    order = sorted(rows, key=lambda r: (-(r.get('field') or 0), r.get('race_id', '')))
    ctrl_band, i = {}, 0
    for b, n in zip(BANDS, sizes):
        for r in order[i:i + n]:
            ctrl_band[id(r)] = b
        i += n
    ctrl = _band_table(rows, lambda r: ctrl_band.get(id(r)))
    return {'ASI_BAND_CALIBRATION': cand, 'ASI_BLIND_SAME_SIZE_CONTROL': ctrl,
            'w_capture_spread': {'candidate': _spread(cand), 'control': _spread(ctrl)},
            'races': len(rows)}


def trio_box_coverage(arm: dict, top3) -> dict:
    cols = arm.get('columns') or [[], [], []]
    nominal = {frozenset(c) for c in itertools.product(*cols) if len(set(c)) == 3}
    bought = {frozenset(str(x) for x in t['selection']) for t in arm.get('tickets') or [] if t['bet_type'] == 'TRIO'}
    s = frozenset(str(x) for x in (top3 or [])[:3]) if top3 and len(top3) >= 3 else None
    return {'trio_type': arm.get('trio_type'), 'nominal': len(nominal), 'bought': len(bought & nominal),
            'coverage': round(len(bought & nominal) / len(nominal), 3) if nominal else None,
            'top3_nominal': bool(s and s in nominal), 'top3_bought': bool(s and s in bought),
            'box_budget_cut': bool(s and s in nominal and s not in bought)}


def production_trio_hit(tickets, top3) -> dict:
    """Control for TRIO_BOX_COVERAGE: did the Production FINAL buy the actual top-3 set as 三連複?"""
    trio = {frozenset(str(x) for x in t['selection']) for t in tickets or [] if t.get('bet_type') == 'TRIO'}
    s = frozenset(str(x) for x in (top3 or [])[:3]) if top3 and len(top3) >= 3 else None
    return {'trio_bought': len(trio), 'top3_bought': bool(s and s in trio)}


def _fixture_rows(root: Path, date8: str) -> list:
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from jra_day_failure_fixtures import classify
    out = []
    for r in classify(root, date8):
        rank_top3 = r.get('static_rank_top3') or [None]
        out.append({'race_id': r['race_id'], 'ASI': r.get('ASI'), 'field': (r.get('role_width') or {}).get('field'),
                    'winner_in_W': r['top3'][0] in r['W'], 'winner_static1': rank_top3[0] == 1,
                    'invested': bool(r.get('investment')), 'paid': (r.get('payout') or 0) > 0})
    return out


def report(root: Path) -> dict:
    dates = sorted({Path(p).stem.split('-')[3] for p in glob.glob(str(root / 'runtime/final_artifacts/KM-JRA-*-[0-9][0-9][0-9][0-9][0-9][0-9][0-9][0-9]-R*.json'))})
    fwd, ref = [], []
    for d in dates:
        try:
            rows = _fixture_rows(root, d)
        except (KeyError, TypeError, ValueError):   # older cards without the v2 RESULT shape
            continue
        (fwd if d >= FIRST_ELIGIBLE else ref).extend(rows)
    box = {'forward': [], 'reference': []}
    prod = {'forward': [], 'reference': []}
    for p in sorted(glob.glob(str(root / 'runtime/jra_multi_primary/20[0-9][0-9]-*/KM-JRA-*.json'))):
        pre = json.loads(Path(p).read_text())
        rp = root / 'runtime/results' / f"{pre['race_id']}.json"
        if not rp.exists():
            continue
        fo = (json.loads(rp.read_text()).get('official_result') or {}).get('finish_order')
        if not fo:
            continue
        top3 = [str(x) for x in fo[:3]]
        d = pre['race_id'].split('-')[3]
        k = 'forward' if d >= FIRST_ELIGIBLE else 'reference'
        for a, arm in (pre.get('arms') or {}).items():
            box[k].append({'race_id': pre['race_id'], 'arm': a, **trio_box_coverage(arm, top3)})
        if pre.get('arms'):   # same races as the MP arm rows
            prod[k].append({'race_id': pre['race_id'], **production_trio_hit((pre.get('production') or {}).get('tickets'), top3)})
    return {'profile': PROFILE, 'production_effect': 'NONE', 'first_eligible_card': FIRST_ELIGIBLE,
            'forward': asi_calibration(fwd),
            'reference_known_results': asi_calibration(ref),
            'reference_note': 'cards before first_eligible_card: 結果を知った上の参考値、Forward OOS ではない',
            'trio_box_coverage': {k: {'rows': len(v), 'box_budget_cut': sum(x['box_budget_cut'] for x in v),
                                      'top3_nominal': sum(x['top3_nominal'] for x in v),
                                      'top3_bought': sum(x['top3_bought'] for x in v)} for k, v in box.items()},
            'trio_box_coverage_production_control': {k: {'races': len(v), 'trio_bought': sum(x['trio_bought'] for x in v),
                                                         'top3_bought': sum(x['top3_bought'] for x in v)}
                                                     for k, v in prod.items()}}


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--root', default='.')
    a = ap.parse_args()
    print(json.dumps(report(Path(a.root).resolve()), ensure_ascii=False, indent=1))
