from runtime.local_autopilot.run import paper_bets_cell


def test_all_rows_and_total_shown():
    t = [{"k": "単勝", "b": "7", "pt": 1}, {"k": "馬単", "b": "7→5,2", "pt": 2},
         {"k": "三連複", "b": "2-5-7 / 3-5-7 / 5-7-10 / 2-3-7 / 2-7-10", "pt": 5}]
    c = paper_bets_cell(t)
    assert "三連複 2-5-7" in c and c.endswith("計8点")
    assert c.count("<br>") == 3


def test_missing_points_no_total():
    c = paper_bets_cell([{"k": "単勝", "b": "3"}, {"k": "馬単", "b": "3→1", "pt": 1}])
    assert "計" not in c and "単勝 3" in c and "馬単 3→1（1点）" in c


def test_empty():
    assert paper_bets_cell([]) == "" and paper_bets_cell(None) == ""
