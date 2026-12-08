from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Config(SdkBaseModel):
    bucket_name: str = Field(alias="bucketName")
    """S3 bucket name."""

    key_prefix: Optional[str] = Field(default=UNSET, alias="keyPrefix")
    """S3 prefix."""


class S3ConfigDict(TypedDict):
    bucket_name: str
    key_prefix: NotRequired[str]
