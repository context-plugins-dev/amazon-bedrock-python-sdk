from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AutomatedReasoningPolicyUpdateVariableAnnotation(SdkBaseModel):
    name: str
    """The current name of the variable to update."""

    new_name: Optional[str] = Field(default=UNSET, alias="newName")
    """The new name for the variable, if you want to rename it. If not provided, the name remains unchanged."""

    description: Optional[str] = UNSET
    """The new description for the variable, replacing the previous description."""


class AutomatedReasoningPolicyUpdateVariableAnnotationDict(TypedDict):
    name: str
    new_name: NotRequired[str]
    description: NotRequired[str]
