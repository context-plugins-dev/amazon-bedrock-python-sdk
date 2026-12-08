from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_type_value_annotation import (
    AutomatedReasoningPolicyTypeValueAnnotation,
    AutomatedReasoningPolicyTypeValueAnnotationDict,
)


class AutomatedReasoningPolicyUpdateTypeAnnotation(SdkBaseModel):
    name: str
    """The current name of the custom type to update."""

    new_name: Optional[str] = Field(default=UNSET, alias="newName")
    """The new name for the custom type, if you want to rename it. If not provided, the name remains unchanged."""

    description: Optional[str] = UNSET
    """The new description for the custom type, replacing the previous description."""

    values: list[AutomatedReasoningPolicyTypeValueAnnotation]
    """The updated list of values for the custom type, which can include additions, modifications, or removals."""


class AutomatedReasoningPolicyUpdateTypeAnnotationDict(TypedDict):
    name: str
    new_name: NotRequired[str]
    description: NotRequired[str]
    values: list[AutomatedReasoningPolicyTypeValueAnnotationDict]
