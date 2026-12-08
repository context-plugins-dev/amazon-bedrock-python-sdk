from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AudioSegmentationConfiguration(SdkBaseModel):
    fixed_length_duration: int = Field(alias="fixedLengthDuration")
    """The duration in seconds for each audio segment. Audio files will be divided into chunks of this length for
    processing."""


class AudioSegmentationConfigurationDict(TypedDict):
    fixed_length_duration: int
