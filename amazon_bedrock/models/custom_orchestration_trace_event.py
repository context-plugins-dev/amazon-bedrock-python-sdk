from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomOrchestrationTraceEvent(SdkBaseModel):
    text: Optional[str] = UNSET
    """The text that prompted the event at this step."""


class CustomOrchestrationTraceEventDict(TypedDict):
    text: NotRequired[str]
