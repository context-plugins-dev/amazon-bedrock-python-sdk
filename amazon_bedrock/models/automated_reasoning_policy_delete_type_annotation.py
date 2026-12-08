from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyDeleteTypeAnnotation(SdkBaseModel):
    name: str
    """The name of the custom type to delete from the policy. The type must not be referenced by any variables or
    rules."""


class AutomatedReasoningPolicyDeleteTypeAnnotationDict(TypedDict):
    name: str
