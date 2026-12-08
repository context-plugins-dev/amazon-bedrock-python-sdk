from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_scenario import AutomatedReasoningPolicyScenario, AutomatedReasoningPolicyScenarioDict


class GetAutomatedReasoningPolicyNextScenarioResponse(SdkBaseModel):
    policy_arn: str = Field(alias="policyArn")
    """The Amazon Resource Name (ARN) of the Automated Reasoning policy."""

    scenario: Optional[AutomatedReasoningPolicyScenario] = UNSET


class GetAutomatedReasoningPolicyNextScenarioResponseDict(TypedDict):
    policy_arn: str
    scenario: NotRequired[AutomatedReasoningPolicyScenarioDict]
