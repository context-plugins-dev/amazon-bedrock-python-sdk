from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VideoSegment(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """The S3 URI where this specific video segment is stored in the multimodal storage destination."""

    summary: Optional[str] = UNSET
    """A text summary describing the content of the video segment."""


class VideoSegmentDict(TypedDict):
    s3_uri: str
    summary: NotRequired[str]
