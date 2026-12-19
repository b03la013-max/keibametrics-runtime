"""Only the public evaluator and fabricated observations."""

import pytest
from copy import deepcopy
import workout_parity as P


@pytest.fixture(scope="module")
def arms():
    return P.run()


def test_priority_only_is_not_a_safe_fix(arms):
    current, priority = arms["current"], arms["priority_only_rejected"]
    assert current["X"]["selected"] == "EXCEPTIONAL"
    assert current["X"]["generated"] == "NEUTRAL"
    assert current["none"]["selected"] == priority["X"]["selected"] == "NEUTRAL"
    assert current["X"]["ZAI_WIN"] == 75.289227 and priority["X"]["ZAI_WIN"] == 74.586193
    assert current["X"]["TRI"] == 59.68 and priority["X"]["TRI"] == 53.08
    assert current["X"]["SSI"] == 83.56 and priority["X"]["SSI"] == 80.56
    assert arms["align_only"]["C"]["generated"] == "EXCEPTIONAL"
    assert arms["align_only"]["C"]["selected"] == "CAUTION"


def test_alias_and_source_binding_must_be_evaluated_together(arms):
    fixed = arms["combined"]
    assert fixed["X"] == fixed["C"] == fixed["none"]
    assert fixed["X"]["selected"] == "EXCEPTIONAL" and fixed["X"]["course"] == "美浦W"
    assert fixed["X"]["selected_source"] == "REGISTERED_JRA_COMMON"
    assert fixed["X"]["TRI"] == 59.68 and fixed["X"]["ZAI_WIN"] == 75.289227


@pytest.mark.parametrize("lap", [115, 126, 129, 132])
def test_old_candidate_cannot_promote_miho_even_on_a_coincident_band(lap):
    src = P.flow.t.baseline(P.fixture(lap))
    stubs = P.build_source_runner_stubs(src)
    before = deepcopy(stubs)
    with pytest.raises(ValueError, match="WORKOUT_MIHO_PARITY_REQUIRED"):
        P.workout_candidate.seed_matched_workout(stubs, src)
    assert before == stubs


def test_grid_only_authorizes_the_known_hc_and_wc_course_labels():
    for label in ("栗東坂路", "美浦坂路", "栗東CW", "美浦W"):
        for t in range(80, 201):
            ref = "CW" if label in ("美浦W", "栗東CW") else "坂"
            assert P.candidate(t / 10, label) == P.workout_final_1f_band(t / 10, ref)
    assert len([i for i in range(80, 201) if P.candidate(i / 10, "美浦W") != "NEUTRAL"]) == 117
    assert P.candidate(11.5, "架空の別コース") == P.workout_final_1f_band(11.5, "架空の別コース")
