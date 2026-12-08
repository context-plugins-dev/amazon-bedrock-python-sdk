from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TimestampSegment(SdkBaseModel):
    start_time_millis: int = Field(alias="startTimeMillis")
    """Start timestamp in milliseconds"""

    end_time_millis: int = Field(alias="endTimeMillis")
    """End timestamp in milliseconds"""


class TimestampSegmentDict(TypedDict):
    start_time_millis: int
    end_time_millis: int
