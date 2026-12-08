from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .automation_stream_update import AutomationStreamUpdate, AutomationStreamUpdateDict


class StreamUpdate(SdkBaseModel):
    """Exactly one member is set."""

    automation_stream_update: Optional[AutomationStreamUpdate] = Field(default=UNSET, alias="automationStreamUpdate")


class StreamUpdateDict(TypedDict):
    automation_stream_update: NotRequired[AutomationStreamUpdateDict]
