from __future__ import annotations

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


class AutomatedReasoningPolicyDefinition(SdkBaseModel):
    version: Optional[str] = UNSET
    """The version of the policy definition format."""

    types: Optional[list[AutomatedReasoningPolicyDefinitionType]] = UNSET
    """The custom user-defined vairable types used in the policy. Types are enum-based variable types that provide
    additional context beyond the predefined variable types."""

    rules: Optional[list[AutomatedReasoningPolicyDefinitionRule]] = UNSET
    """The formal logic rules extracted from the source document. Rules define the logical constraints that determine
    whether model responses are valid, invalid, or satisfiable."""

    variables: Optional[list[AutomatedReasoningPolicyDefinitionVariable]] = UNSET
    """The variables that represent concepts in the policy. Variables can have values assigned when translating natural
    language into formal logic. Their descriptions are crucial for accurate translation."""


class AutomatedReasoningPolicyDefinitionDict(TypedDict):
    version: NotRequired[str]
    types: NotRequired[list[AutomatedReasoningPolicyDefinitionTypeDict]]
    rules: NotRequired[list[AutomatedReasoningPolicyDefinitionRuleDict]]
    variables: NotRequired[list[AutomatedReasoningPolicyDefinitionVariableDict]]
