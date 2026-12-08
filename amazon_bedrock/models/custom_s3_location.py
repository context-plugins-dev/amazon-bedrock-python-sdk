from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomS3Location(SdkBaseModel):
    uri: str
    """The S3 URI of the file containing the content to ingest."""

    bucket_owner_account_id: Optional[str] = Field(default=UNSET, alias="bucketOwnerAccountId")
    """The identifier of the Amazon Web Services account that owns the S3 bucket containing the content to ingest."""


class CustomS3LocationDict(TypedDict):
    uri: str
    bucket_owner_account_id: NotRequired[str]
