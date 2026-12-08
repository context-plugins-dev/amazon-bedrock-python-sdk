from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_mutation import AutomatedReasoningPolicyMutation, AutomatedReasoningPolicyMutationDict


class AutomatedReasoningPolicyBuildStepContext(SdkBaseModel):
    """Exactly one member is set."""

    planning: Optional[dict[str, Any]] = UNSET
    mutation: Optional[AutomatedReasoningPolicyMutation] = UNSET
    """Exactly one member is set."""


class AutomatedReasoningPolicyBuildStepContextDict(TypedDict):
    planning: NotRequired[dict[str, Any]]
    mutation: NotRequired[AutomatedReasoningPolicyMutationDict]
