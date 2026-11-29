"""Owner 2026-11-29 decision ①: say on the card when a paid source family was missing."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'runtime'))
from jra_presentation import source_family_note, SOURCE_NOTE_EFFECTIVE_DATE


def _final(date8, families):
    refs = [f'SUPP:{f}-X{i}' for i, f in enumerate(families)]
    return {'race_id': f'KM-JRA-TKY-{date8}-R01',
            'final_prediction_package': {'runner_features': {'1': {'evidence_refs': refs}}}}


def test_before_effective_date_no_note_keeps_archived_bytes():
    assert SOURCE_NOTE_EFFECTIVE_DATE == '20261130'
    assert source_family_note(_final('20261129', ['BLOODB', 'KEIBABOOK'])) is None


def test_all_three_present_shows_plain_line():
    note = source_family_note(_final('20261130', ['BLOODB', 'KEIBABOOK', 'TSL']))
    assert note == '情報源 ブラッドバイアス○／競馬ブック○／TSL○'


def test_tsl_missing_early_race_is_annotated():
    note = source_family_note(_final('20261130', ['BLOODB', 'KEIBABOOK']))
    assert 'TSL×' in note and '注記：TSLなしで作成' in note and '公開前' in note
    assert '後から直さない' in note


def test_other_missing_families_are_listed_without_tsl_reason():
    note = source_family_note(_final('20261206', ['TSL']))
    assert 'ブラッドバイアス×' in note and '競馬ブック×' in note
    assert '注記：ブラッドバイアス・競馬ブックなしで作成' in note and '公開前' not in note


def test_real_archived_finals_are_untouched():
    for rid in ('KM-JRA-TKY-20261129-R01', 'KM-JRA-TKY-20261129-R11'):
        path = ROOT / 'runtime' / 'final_artifacts' / f'{rid}.json'
        assert source_family_note(json.loads(path.read_text())) is None


def test_bad_race_id_is_ignored():
    assert source_family_note({'race_id': 'junk'}) is None
