from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyDeleteVariableAnnotation(SdkBaseModel):
    name: str
    """The name of the variable to delete from the policy. The variable must not be referenced by any rules."""


class AutomatedReasoningPolicyDeleteVariableAnnotationDict(TypedDict):
    name: str
