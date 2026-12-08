from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AudioSegment(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """The S3 URI where this specific audio segment is stored in the multimodal storage destination."""

    transcription: Optional[str] = UNSET
    """The text transcription of the audio segment content."""


class AudioSegmentDict(TypedDict):
    s3_uri: str
    transcription: NotRequired[str]
