from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_definition_variable import (
    AutomatedReasoningPolicyDefinitionVariable,
    AutomatedReasoningPolicyDefinitionVariableDict,
)


class AutomatedReasoningPolicyUpdateVariableMutation(SdkBaseModel):
    variable: AutomatedReasoningPolicyDefinitionVariable


class AutomatedReasoningPolicyUpdateVariableMutationDict(TypedDict):
    variable: AutomatedReasoningPolicyDefinitionVariableDict
