from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AsyncInvokeS3OutputDataConfig(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """An object URI starting with s3://."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="kmsKeyId")
    """A KMS encryption key ID."""

    bucket_owner: Optional[str] = Field(default=UNSET, alias="bucketOwner")
    """If the bucket belongs to another AWS account, specify that account's ID."""


class AsyncInvokeS3OutputDataConfigDict(TypedDict):
    s3_uri: str
    kms_key_id: NotRequired[str]
    bucket_owner: NotRequired[str]
