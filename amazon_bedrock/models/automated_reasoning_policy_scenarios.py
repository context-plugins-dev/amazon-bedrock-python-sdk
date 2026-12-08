from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_scenario import AutomatedReasoningPolicyScenario, AutomatedReasoningPolicyScenarioDict


class AutomatedReasoningPolicyScenarios(SdkBaseModel):
    policy_scenarios: list[AutomatedReasoningPolicyScenario] = Field(alias="policyScenarios")
    """Represents a collection of generated policy scenarios."""


class AutomatedReasoningPolicyScenariosDict(TypedDict):
    policy_scenarios: list[AutomatedReasoningPolicyScenarioDict]
