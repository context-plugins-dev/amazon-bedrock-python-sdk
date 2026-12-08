from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.completion_reason import CompletionReasonOrStr


class FlowCompletionEvent(SdkBaseModel):
    completion_reason: CompletionReasonOrStr = Field(alias="completionReason")
    """The reason that the flow completed."""


class FlowCompletionEventDict(TypedDict):
    completion_reason: CompletionReasonOrStr
