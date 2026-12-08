from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_definition import (
    AutomatedReasoningPolicyDefinition,
    AutomatedReasoningPolicyDefinitionDict,
)


class ExportAutomatedReasoningPolicyVersionResponse(SdkBaseModel):
    policy_definition: AutomatedReasoningPolicyDefinition = Field(alias="policyDefinition")


class ExportAutomatedReasoningPolicyVersionResponseDict(TypedDict):
    policy_definition: AutomatedReasoningPolicyDefinitionDict
