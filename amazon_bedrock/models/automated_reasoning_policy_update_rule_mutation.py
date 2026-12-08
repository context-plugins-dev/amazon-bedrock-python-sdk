from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_definition_rule import (
    AutomatedReasoningPolicyDefinitionRule,
    AutomatedReasoningPolicyDefinitionRuleDict,
)


class AutomatedReasoningPolicyUpdateRuleMutation(SdkBaseModel):
    rule: AutomatedReasoningPolicyDefinitionRule


class AutomatedReasoningPolicyUpdateRuleMutationDict(TypedDict):
    rule: AutomatedReasoningPolicyDefinitionRuleDict
