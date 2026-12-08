from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AutomatedReasoningPolicyDeleteRuleMutation(SdkBaseModel):
    id: str
    """The unique identifier of the rule to delete."""


class AutomatedReasoningPolicyDeleteRuleMutationDict(TypedDict):
    id: str
