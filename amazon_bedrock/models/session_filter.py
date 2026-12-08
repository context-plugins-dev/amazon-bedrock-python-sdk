from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.event_filter import EventFilterOrStr


class SessionFilter(SdkBaseModel):
    event_filter: Optional[EventFilterOrStr] = Field(default=UNSET, alias="eventFilter")
    """The event filter condition to apply. Use this to filter sessions based on event presence."""


class SessionFilterDict(TypedDict):
    event_filter: NotRequired[EventFilterOrStr]
