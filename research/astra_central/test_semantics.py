from copy import deepcopy
import pytest
import runner_semantics as R


@pytest.fixture(scope="module")
def results():
    return R.run()


@pytest.mark.parametrize("tag", ["1", "2", "3"])
def test_prestart_counterexamples(results, tag):
    a = results["history"]
    for n in range(5):
        case = a[str(n)][tag]
        guard = case["input_status"]
        assert (
            guard["prestart"] == 1
            and guard["poststart"] == 0
            and guard["comparison"] == "COUNTS_AGREE_ONLY"
        )
        assert guard["count_if_excluding_prestart"] == n
        assert case["observed"]["career"] == n + 1
    assert (a["0"][tag]["observed"]["profile"], a["0"][tag]["observed"]["zai"]) == (
        "LOW_CAREER",
        56.111755,
    )
    assert (a["0"]["absent"]["observed"]["profile"], a["0"]["absent"]["observed"]["zai"]) == (
        "NEWCOMER",
        59.080068,
    )
    assert a["3"][tag]["observed"]["profile"] == "ESTABLISHED"
    assert a["3"]["absent"]["observed"]["profile"] == "LOW_CAREER"
    assert a["4"][tag]["observed"]["first_runs"] == [None, 1, 1, 1]
    assert a["4"]["absent"]["observed"]["first_runs"] == [1, 1, 1, 1]


@pytest.mark.parametrize("tag", ["4", "5", "6", "7"])
def test_without_finish_does_not_imply_scratched(tag):
    b = R.historical(tag, 2)
    key = "2095100001"
    x = R.starts(b, {key: 3})[key]
    assert x["poststart"] == 1 and x["no_finish"] == 1
    assert x["count_if_excluding_prestart"] == 3 and x["comparison"] == "COUNTS_AGREE_ONLY"
    assert R.starts(b)[key]["comparison"] == "UNKNOWN"
    assert R.starts(b, {key: 4})[key]["comparison"] == "CHECK_UNDERCOUNT"
    assert R.starts(b, {key: 2})[key]["comparison"] == "CHECK_OVERCOUNT"


def test_history_reference_must_not_resolve_contradictions():
    b = R.historical("1", 2)
    key = "2095100001"
    a = deepcopy(b)
    a["records"]["PAST_SE"].append(a["records"]["PAST_SE"][0])
    d = R.starts(a, {key: 2})[key]
    assert d["comparison"] == "UNKNOWN" and "DUPLICATE" in d["issues"]
    assert R.starts(b, {key: True})[key]["comparison"] == "UNKNOWN"
    assert R.starts(R.historical("9", 2), {key: 3})[key]["comparison"] == "UNKNOWN"


def test_rank_tie_is_not_corrupt_or_a_strict_order(results):
    d = results["market"]
    assert d["joint_tie"]["market"]["status"] == "TIED_OBSERVATION"
    assert d["joint_tie"]["market"]["groups"] == [
        dict(rank=1, members=["1", "2"]),
        dict(rank=3, members=["3"]),
    ]
    assert d["same_price_distinct_rank"]["market"]["status"] == "ORDER_OBSERVED"
    assert d["distinct_price_same_rank"]["market"]["status"] == "RECONCILE"
    assert d["joint_tie"]["vmi"] == 76.588235 and d["same_price_distinct_rank"]["vmi"] == 60.470588


def test_market_is_invariant_to_input_order():
    ids = [
        dict(runner_id=str(i + 1), win_odds=p, popularity_rank=r)
        for i, (p, r) in enumerate([(2.1, 1), (2.1, 1), (9.0, 3)])
    ]
    assert R.grouped_market(ids) == R.grouped_market(ids[::-1])
    with pytest.raises(ValueError, match="INVALID_ACTIVE"):
        R.grouped_market(ids + ids)


def test_tie_only_blocks_strict_benchmark_not_data_quality():
    import quality_audit as qa

    b = R.flow.sample()
    row = R.f.o1("01011445", {1: 2.1, 2: 2.1, 3: 9})
    b["records"]["O1"][-1] = R.f.ent([R.flow.edit(row, {58: "01"})])[0]
    artifact = R.flow.t.baseline(b)
    summary = qa.coverage(b, artifact)
    assert summary["issues"] == []
    assert "STRICT_ORDER_NOT_IDENTIFIED_BY_TIED_RANKS" in summary["unknown"]
