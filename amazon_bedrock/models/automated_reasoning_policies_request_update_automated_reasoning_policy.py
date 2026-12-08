from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_definition import (
    AutomatedReasoningPolicyDefinition,
    AutomatedReasoningPolicyDefinitionDict,
)


class AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicy(SdkBaseModel):
    policy_definition: AutomatedReasoningPolicyDefinition = Field(alias="policyDefinition")
    name: Optional[str] = UNSET
    """The updated name for the Automated Reasoning policy."""

    description: Optional[str] = UNSET
    """The updated description for the Automated Reasoning policy."""


class AutomatedReasoningPoliciesRequestUpdateAutomatedReasoningPolicyDict(TypedDict):
    policy_definition: AutomatedReasoningPolicyDefinitionDict
    name: NotRequired[str]
    description: NotRequired[str]
