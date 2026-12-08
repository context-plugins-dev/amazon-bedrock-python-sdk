from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automated_reasoning_policy_annotated_line import (
    AutomatedReasoningPolicyAnnotatedLine,
    AutomatedReasoningPolicyAnnotatedLineDict,
)


class AutomatedReasoningPolicyAnnotatedContent(SdkBaseModel):
    """Exactly one member is set."""

    line: Optional[AutomatedReasoningPolicyAnnotatedLine] = UNSET


class AutomatedReasoningPolicyAnnotatedContentDict(TypedDict):
    line: NotRequired[AutomatedReasoningPolicyAnnotatedLineDict]
