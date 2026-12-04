
from .models import (
    AgentResult,
    EvaluationResult,
    EvaluationScenario,
)


def evaluate_response(
    scenario: EvaluationScenario,
    agent_result: AgentResult,
) -> EvaluationResult:
    """
    Compare an agent's response with the expected output.

    This initial evaluator uses exact text matching
    after removing leading and trailing whitespace.
    """

    actual = agent_result.output.strip()
    expected = scenario.expected_output.strip()

    if not actual:
        return EvaluationResult(
            scenario_id=scenario.scenario_id,
            status="inconclusive",
            expected_output=expected,
            actual_output=actual,
            execution_time=agent_result.execution_time,
            message="The agent returned an empty response.",
        )

    if actual == expected:
        return EvaluationResult(
            scenario_id=scenario.scenario_id,
            status="passed",
            expected_output=expected,
            actual_output=actual,
            execution_time=agent_result.execution_time,
            message="The agent produced the expected output.",
        )

    return EvaluationResult(
        scenario_id=scenario.scenario_id,
        status="failed",
        expected_output=expected,
        actual_output=actual,
        execution_time=agent_result.execution_time,
        message="The agent output did not match the expected output.",
    )
