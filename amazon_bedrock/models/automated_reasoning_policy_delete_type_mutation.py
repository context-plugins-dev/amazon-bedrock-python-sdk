from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyDeleteTypeMutation(SdkBaseModel):
    name: str
    """The name of the custom type to delete."""


class AutomatedReasoningPolicyDeleteTypeMutationDict(TypedDict):
    name: str
