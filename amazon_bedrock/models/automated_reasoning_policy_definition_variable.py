from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyDefinitionVariable(SdkBaseModel):
    name: str
    """The name of the variable. Use descriptive names that clearly indicate the concept being represented."""

    type_: str = Field(alias="type")
    """The data type of the variable. Valid types include bool, int, real, enum, and custom types that you can
    provide."""

    description: str
    """The description of the variable that explains what it represents and how users might refer to it. Clear and
    comprehensive descriptions are essential for accurate natural language translation."""


class AutomatedReasoningPolicyDefinitionVariableDict(TypedDict):
    name: str
    type_: str
    description: str
