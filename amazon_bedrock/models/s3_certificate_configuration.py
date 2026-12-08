from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3CertificateConfiguration(SdkBaseModel):
    uri: str
    """The URI of the Amazon S3 object that contains the PEM-encoded certificate."""

    bucket_owner_account_id: Optional[str] = Field(default=UNSET, alias="bucketOwnerAccountId")
    """The account ID of the Amazon S3 bucket owner. This ID is used for cross-account access to the bucket."""


class S3CertificateConfigurationDict(TypedDict):
    uri: str
    bucket_owner_account_id: NotRequired[str]
