from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .video_standard_extraction import VideoStandardExtraction, VideoStandardExtractionDict
from .video_standard_generative_field import VideoStandardGenerativeField, VideoStandardGenerativeFieldDict


class VideoStandardOutputConfiguration(SdkBaseModel):
    extraction: Optional[VideoStandardExtraction] = UNSET
    generative_field: Optional[VideoStandardGenerativeField] = Field(default=UNSET, alias="generativeField")


class VideoStandardOutputConfigurationDict(TypedDict):
    extraction: NotRequired[VideoStandardExtractionDict]
    generative_field: NotRequired[VideoStandardGenerativeFieldDict]
