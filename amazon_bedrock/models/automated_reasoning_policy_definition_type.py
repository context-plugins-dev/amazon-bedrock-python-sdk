from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_definition_type_value import (
    AutomatedReasoningPolicyDefinitionTypeValue,
    AutomatedReasoningPolicyDefinitionTypeValueDict,
)


class AutomatedReasoningPolicyDefinitionType(SdkBaseModel):
    name: str
    """The name of the custom type."""

    description: Optional[str] = UNSET
    """The description of what the custom type represents."""

    values: list[AutomatedReasoningPolicyDefinitionTypeValue]
    """The possible values for this enum-based type, each with its own description."""


class AutomatedReasoningPolicyDefinitionTypeDict(TypedDict):
    name: str
    description: NotRequired[str]
    values: list[AutomatedReasoningPolicyDefinitionTypeValueDict]
