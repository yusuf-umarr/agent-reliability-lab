
from typing import Literal

from .models import (
    AgentResult,
    EvaluationResult,
    EvaluationScenario,
)


EvaluationStrategy = Literal["exact", "normalized", "contains"]


def normalize_text(text: str) -> str:
    """Normalize text by ignoring case and repeated whitespace."""
    return " ".join(text.casefold().split())


def evaluate_response(
    scenario: EvaluationScenario,
    agent_result: AgentResult,
    strategy: EvaluationStrategy = "exact",
) -> EvaluationResult:
    """
    Evaluate an AI agent response using a configurable strategy.

    Supported strategies:
    - exact: Exact text comparison after trimming whitespace.
    - normalized: Case-insensitive comparison with normalized whitespace.
    - contains: Checks whether the expected output appears in the response.
    """

    actual = agent_result.output.strip()
    expected = scenario.expected_output.strip()

    if strategy not in ("exact", "normalized", "contains"):
        raise ValueError(f"Unsupported evaluation strategy: {strategy}")

    if not actual:
        return EvaluationResult(
            scenario_id=scenario.scenario_id,
            status="inconclusive",
            expected_output=expected,
            actual_output=actual,
            execution_time=agent_result.execution_time,
            message="The agent returned an empty response.",
        )

    if not expected:
        return EvaluationResult(
            scenario_id=scenario.scenario_id,
            status="inconclusive",
            expected_output=expected,
            actual_output=actual,
            execution_time=agent_result.execution_time,
            message="The expected output is empty.",
        )

    if strategy == "exact":
        passed = actual == expected

    elif strategy == "normalized":
        passed = normalize_text(actual) == normalize_text(expected)

    else:
        passed = normalize_text(expected) in normalize_text(actual)

    if passed:
        return EvaluationResult(
            scenario_id=scenario.scenario_id,
            status="passed",
            expected_output=expected,
            actual_output=actual,
            execution_time=agent_result.execution_time,
            message=f"Response passed using the {strategy} strategy.",
        )

    return EvaluationResult(
        scenario_id=scenario.scenario_id,
        status="failed",
        expected_output=expected,
        actual_output=actual,
        execution_time=agent_result.execution_time,
        message=f"Response failed using the {strategy} strategy.",
    )
