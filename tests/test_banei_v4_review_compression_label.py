"""2026-12-05 反省会：P1:COMPRESSION_LOSS の説明を着順の組が消えた段階（drop_path）に合わせる（id・数え方は不変）。"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'runtime' / 'banei_autopilot'))

import review  # noqa: E402


def test_not_formed_is_not_called_compression():
    # 12/05 11R の型：圧縮で外した券 0、三連複・三連単とも NOT_FORMED（◎1頭軸で作られず）
    w = review.compression_loss_what('NOT_FORMED', 'NOT_FORMED')
    assert '組み立て' in w and '圧縮で外した券ではない' in w and '30点への圧縮で券面から外れた' not in w


def test_removed_is_compression():
    w = review.compression_loss_what('SELECTED', 'REMOVED:REDUNDANT-THIN-THIRD')
    assert '30点への圧縮で券面から外れた' in w and 'REMOVED:REDUNDANT-THIN-THIRD' in w


def test_mixed_and_unknown():
    assert '両' not in review.compression_loss_what('NOT_FORMED', 'REMOVED:CAP-STOP-EXACT')
    assert '作られなかった券がある' in review.compression_loss_what('NOT_FORMED', 'REMOVED:CAP-STOP-EXACT')
    assert '30点に収める段階' in review.compression_loss_what(None, None)
