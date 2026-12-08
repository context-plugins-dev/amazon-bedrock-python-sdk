from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_definition_rule import (
    AutomatedReasoningPolicyDefinitionRule,
    AutomatedReasoningPolicyDefinitionRuleDict,
)
from .automated_reasoning_policy_definition_type import (
    AutomatedReasoningPolicyDefinitionType,
    AutomatedReasoningPolicyDefinitionTypeDict,
)
from .automated_reasoning_policy_definition_variable import (
    AutomatedReasoningPolicyDefinitionVariable,
    AutomatedReasoningPolicyDefinitionVariableDict,
)


class AutomatedReasoningPolicyDefinitionElement(SdkBaseModel):
    """Exactly one member is set."""

    policy_definition_variable: Optional[AutomatedReasoningPolicyDefinitionVariable] = Field(
        default=UNSET, alias="policyDefinitionVariable"
    )
    policy_definition_type: Optional[AutomatedReasoningPolicyDefinitionType] = Field(
        default=UNSET, alias="policyDefinitionType"
    )
    policy_definition_rule: Optional[AutomatedReasoningPolicyDefinitionRule] = Field(
        default=UNSET, alias="policyDefinitionRule"
    )


class AutomatedReasoningPolicyDefinitionElementDict(TypedDict):
    policy_definition_variable: NotRequired[AutomatedReasoningPolicyDefinitionVariableDict]
    policy_definition_type: NotRequired[AutomatedReasoningPolicyDefinitionTypeDict]
    policy_definition_rule: NotRequired[AutomatedReasoningPolicyDefinitionRuleDict]
