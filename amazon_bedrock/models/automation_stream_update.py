from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stream_status_automation_stream_update import StreamStatusAutomationStreamUpdateOrStr


class AutomationStreamUpdate(SdkBaseModel):
    stream_status: Optional[StreamStatusAutomationStreamUpdateOrStr] = Field(default=UNSET, alias="streamStatus")
    """The status of the automation stream."""


class AutomationStreamUpdateDict(TypedDict):
    stream_status: NotRequired[StreamStatusAutomationStreamUpdateOrStr]
