from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .timestamp_segment import TimestampSegment, TimestampSegmentDict


class VideoSegmentConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    timestamp_segment: Optional[TimestampSegment] = Field(default=UNSET, alias="timestampSegment")


class VideoSegmentConfigurationDict(TypedDict):
    timestamp_segment: NotRequired[TimestampSegmentDict]
