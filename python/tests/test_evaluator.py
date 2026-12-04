
from agent_reliability.models import (
    AgentResult,
    EvaluationScenario,
)
from agent_reliability.evaluator import evaluate_response


def create_scenario():
    return EvaluationScenario(
        scenario_id="TEST-001",
        name="Basic response test",
        input_prompt="What is 2 + 2?",
        expected_output="4",
    )


def test_successful_evaluation():
    scenario = create_scenario()
    agent_result = AgentResult(output="4")

    result = evaluate_response(scenario, agent_result)

    assert result.status == "passed"
    assert result.actual_output == "4"


def test_failed_evaluation():
    scenario = create_scenario()
    agent_result = AgentResult(output="5")

    result = evaluate_response(scenario, agent_result)

    assert result.status == "failed"
    assert result.actual_output == "5"


def test_empty_response():
    scenario = create_scenario()
    agent_result = AgentResult(output="")

    result = evaluate_response(scenario, agent_result)

    assert result.status == "inconclusive"
    assert result.actual_output == ""
