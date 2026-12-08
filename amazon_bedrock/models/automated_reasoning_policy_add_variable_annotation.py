from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyAddVariableAnnotation(SdkBaseModel):
    name: str
    """The name of the new variable. This name will be used to reference the variable in rule expressions."""

    type_: str = Field(alias="type")
    """The type of the variable, which can be a built-in type (like string or number) or a custom type defined in the
    policy."""

    description: str
    """A description of what the variable represents and how it should be used in rules."""


class AutomatedReasoningPolicyAddVariableAnnotationDict(TypedDict):
    name: str
    type_: str
    description: str
