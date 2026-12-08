from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Location(SdkBaseModel):
    uri: str
    """An object URI starting with s3://."""

    bucket_owner: Optional[str] = Field(default=UNSET, alias="bucketOwner")
    """If the bucket belongs to another AWS account, specify that account's ID."""


class S3LocationDict(TypedDict):
    uri: str
    bucket_owner: NotRequired[str]
