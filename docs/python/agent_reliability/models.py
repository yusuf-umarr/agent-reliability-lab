
from dataclasses import dataclass
from typing import Literal


EvaluationStatus = Literal["passed", "failed", "inconclusive"]


@dataclass
class EvaluationScenario:
    """Defines a task used to evaluate an AI agent."""

    scenario_id: str
    name: str
    input_prompt: str
    expected_output: str


@dataclass
class AgentResult:
    """Stores the response returned by an AI agent."""

    output: str
    execution_time: float = 0.0


@dataclass
class EvaluationResult:
    """Stores the outcome of an agent evaluation."""

    scenario_id: str
    status: EvaluationStatus
    expected_output: str
    actual_output: str
    execution_time: float
    message: str
