from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class VideoSegmentationConfiguration(SdkBaseModel):
    fixed_length_duration: int = Field(alias="fixedLengthDuration")
    """The duration in seconds for each video segment. Video files will be divided into chunks of this length for
    processing."""


class VideoSegmentationConfigurationDict(TypedDict):
    fixed_length_duration: int
