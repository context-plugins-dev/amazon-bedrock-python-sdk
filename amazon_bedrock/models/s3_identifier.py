from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Identifier(SdkBaseModel):
    s3_bucket_name: Optional[str] = Field(default=UNSET, alias="s3BucketName")
    """The name of the S3 bucket."""

    s3_object_key: Optional[str] = Field(default=UNSET, alias="s3ObjectKey")
    """The S3 object key for the S3 resource."""


class S3IdentifierDict(TypedDict):
    s3_bucket_name: NotRequired[str]
    s3_object_key: NotRequired[str]
