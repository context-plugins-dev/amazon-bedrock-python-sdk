from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automation_stream import AutomationStream, AutomationStreamDict
from .live_view_stream import LiveViewStream, LiveViewStreamDict


class BrowserSessionStream(SdkBaseModel):
    automation_stream: AutomationStream = Field(alias="automationStream")
    live_view_stream: Optional[LiveViewStream] = Field(default=UNSET, alias="liveViewStream")


class BrowserSessionStreamDict(TypedDict):
    automation_stream: AutomationStreamDict
    live_view_stream: NotRequired[LiveViewStreamDict]
