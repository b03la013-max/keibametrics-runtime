"""OD-LOCAL-20261221-T3-PROGRESS (Owner 2026-12-25): the rule text follows the implementation (first -> last call)."""
import hashlib
import json
from pathlib import Path

ERR = Path('profiles/KM_LOCAL_RULE_ERRATA_20261225_T3_PROGRESS.json')


def test_erratum_binds_the_unchanged_registry():
    e = json.loads(ERR.read_text(encoding='utf-8'))
    reg = Path(e['registry']['path'])
    assert hashlib.sha256(reg.read_bytes()).hexdigest() == e['registry']['sha256']
    r = json.loads(reg.read_text(encoding='utf-8'))
    rule = r['component_score_rules']['RFIg-L']['third_corner_progression']
    assert rule['transform'] == e['erratum'][0]['transform_name_in_registry'] == 'EARLY_TO_THIRD_CALL_PROGRESS'
    assert e['erratum'][0]['reads_as'] == 'FIRST_TO_LAST_OBSERVED_CALL_PROGRESS'
    assert e['production_change'].startswith('NONE')


def test_implementation_is_first_to_last_as_the_erratum_says():
    src = Path('runtime/local_nar_evidence_candidate.py').read_text(encoding='utf-8')
    assert 'first = _finish_score(pos[0], fs)' in src and 'last = _finish_score(pos[-1], fs)' in src
    assert 'progress_scores.append(_clamp(50 + (last - first) / 2))' in src
    assert 'maintenance_scores.append(_clamp(50 + (last - first) / 2))' in src
