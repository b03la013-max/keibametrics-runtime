"""ばんえい司令部3 2026-12-12 全12R個別反省（Drive q-1157）§4：新 Receipt の constants_all_sha が、同じ実装
（implementation_sha 同一）なのにレース・Rev ごとに異なっていた。原因は engine.SECOND_SOURCES（lambda の辞書）を
repr で指紋にしていたこと（関数のメモリ番地が入り、tick の別プロセスごとに変わる）。
同じ定数なら別プロセスでも同じ指紋、定数が変われば違う指紋になることを確かめる。記録のみ：formula_sha の意味、
対の照合、昇格判定、券面・30点上限は変えない。"""
import os
import subprocess
import sys

HERE = os.path.join(os.path.dirname(__file__), '..', 'runtime', 'banei_autopilot')
sys.path.insert(0, HERE)
import engine  # noqa: E402
import formula_ledger  # noqa: E402


def _sha_in_subprocess(seed):
    env = dict(os.environ, PYTHONHASHSEED=str(seed))
    out = subprocess.run([sys.executable, '-c', 'import formula_ledger as f; b = f.build(); '
                          'print(b["constants_all_sha"], b["formula_sha"])'],
                         cwd=HERE, env=env, capture_output=True, text=True, check=True)
    return out.stdout.split()


def test_constants_all_sha_stable_across_processes():
    a = _sha_in_subprocess(1)
    b = _sha_in_subprocess(2)
    c = _sha_in_subprocess(3)
    assert a == b == c


def test_no_memory_address_in_constants():
    import json
    body = json.dumps(formula_ledger.all_constants(), ensure_ascii=False)
    assert ' at 0x' not in body
    assert str(formula_ledger.all_constants()['engine.SECOND_SOURCES']['pop']).startswith('callable:')


def test_changed_callable_changes_fingerprint(monkeypatch):
    b0 = formula_ledger.build()
    src = dict(engine.SECOND_SOURCES)
    src['pop'] = lambda r: -(r['pop'] or 50)
    monkeypatch.setattr(engine, 'SECOND_SOURCES', src)
    b1 = formula_ledger.build()
    assert b1['constants_all_sha'] != b0['constants_all_sha']
    assert b1['formula_sha'] == b0['formula_sha']


def test_stable_value_shapes():
    sv = formula_ledger.stable_value
    assert sv({'b': {2, 1}, 'a': (1, 2)}) == {'b': [1, 2], 'a': [1, 2]}

    class X:
        pass
    assert ' at 0x' not in sv(X())
    assert sv(3.5) == 3.5 and sv('s') == 's' and sv(None) is None
