from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyDeleteVariableMutation(SdkBaseModel):
    name: str
    """The name of the variable to delete."""


class AutomatedReasoningPolicyDeleteVariableMutationDict(TypedDict):
    name: str
