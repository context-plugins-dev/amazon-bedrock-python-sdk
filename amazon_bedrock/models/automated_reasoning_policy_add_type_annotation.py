from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .automated_reasoning_policy_definition_type_value import (
    AutomatedReasoningPolicyDefinitionTypeValue,
    AutomatedReasoningPolicyDefinitionTypeValueDict,
)


class AutomatedReasoningPolicyAddTypeAnnotation(SdkBaseModel):
    name: str
    """The name of the new custom type. This name will be used to reference the type in variable definitions and
    rules."""

    description: str
    """A description of what the custom type represents and how it should be used in the policy."""

    values: list[AutomatedReasoningPolicyDefinitionTypeValue]
    """The list of possible values that variables of this type can take, each with its own description and
    identifier."""


class AutomatedReasoningPolicyAddTypeAnnotationDict(TypedDict):
    name: str
    description: str
    values: list[AutomatedReasoningPolicyDefinitionTypeValueDict]
