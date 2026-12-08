from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_location import S3Location, S3LocationDict


class VideoSource(SdkBaseModel):
    """Exactly one member is set."""

    bytes_: Optional[str] = Field(default=UNSET, alias="bytes")
    """Video content encoded in base64."""

    s3_location: Optional[S3Location] = Field(default=UNSET, alias="s3Location")


class VideoSourceDict(TypedDict):
    bytes_: NotRequired[str]
    s3_location: NotRequired[S3LocationDict]
