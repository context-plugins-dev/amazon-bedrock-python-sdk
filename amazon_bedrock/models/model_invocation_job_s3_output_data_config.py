from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModelInvocationJobS3OutputDataConfig(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """The S3 location of the output data."""

    s3_encryption_key_id: Optional[str] = Field(default=UNSET, alias="s3EncryptionKeyId")
    """The unique identifier of the key that encrypts the S3 location of the output data."""

    s3_bucket_owner: Optional[str] = Field(default=UNSET, alias="s3BucketOwner")
    """The ID of the Amazon Web Services account that owns the S3 bucket containing the output data."""


class ModelInvocationJobS3OutputDataConfigDict(TypedDict):
    s3_uri: str
    s3_encryption_key_id: NotRequired[str]
    s3_bucket_owner: NotRequired[str]
