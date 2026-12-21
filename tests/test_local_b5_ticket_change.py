"""B5 n371: races where a candidate's tickets really differ from the delivered ones (evidence only)."""
from runtime.local_autopilot import formal_mix as fm, multiplicity as mp


def test_fingerprint_ignores_order_only_where_the_bet_does():
    a = [('TRIO', [10, 2, 3]), ('EXACTA', [1, 2])]
    assert fm.ticket_fp(a) == fm.ticket_fp([('EXACTA', ['1', '2']), ('TRIO', ['2', '3', '10'])])
    assert fm.ticket_fp(a) != fm.ticket_fp([('TRIO', [2, 3, 10]), ('EXACTA', [2, 1])])
    assert fm.ticket_fp(a) != fm.ticket_fp(a + [('EXACTA', [1, 2])])      # a duplicate ticket is another stake


def test_ticket_change_counts_fallback_races():
    r = (6000, 0, False, 60)
    rows = [{'key': 'A', 'C': r, 'H': r, 'tk': {'C': 'x', 'H': 'x', 'B6xC': 'p', 'B6xH': 'p'}},
            {'key': 'B', 'C': r, 'H': r, 'tk': {'C': 'x', 'H': 'y', 'B6xC': 'p', 'B6xH': 'p'}},
            {'key': 'C', 'C': r, 'H': r},                                   # no fingerprint: unknown, not "same"
            {'key': 'D', 'H': r, 'tk': {'H': 'y'}}]
    t = mp.ticket_change(rows, 'C', 'H')
    assert t == {'known': 2, 'same': 1, 'changed': 1, 'at_30': {'known': 2, 'same': 2, 'changed': 0}}
    assert mp._change_md(t) == '／券面が変わったレース 1/2R（30点では 0/2R）'
    assert mp._change_md(mp.ticket_change([], 'C', 'H')) == '' == mp._change_md(None)
