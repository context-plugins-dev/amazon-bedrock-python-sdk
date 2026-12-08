from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SessionFilterConfig(SdkBaseModel):
    start_time: Optional[str] = Field(default=UNSET, alias="startTime")
    """The start time of the time range. Only sessions with activity at or after this timestamp are included."""

    end_time: Optional[str] = Field(default=UNSET, alias="endTime")
    """The end time of the time range. Only sessions with activity before this timestamp are included."""


class SessionFilterConfigDict(TypedDict):
    start_time: NotRequired[str]
    end_time: NotRequired[str]
