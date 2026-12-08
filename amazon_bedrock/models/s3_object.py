from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Object(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """S3 uri."""

    version: Optional[str] = UNSET
    """S3 object version."""


class S3ObjectDict(TypedDict):
    s3_uri: str
    version: NotRequired[str]
