from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3Configuration(SdkBaseModel):
    uri: Optional[str] = UNSET
    """The URI of the Amazon S3 object. This URI specifies the location of the object in Amazon S3."""

    bucket_owner_account_id: Optional[str] = Field(default=UNSET, alias="bucketOwnerAccountId")
    """The account ID of the Amazon S3 bucket owner. This ID is used for cross-account access to the bucket."""


class S3ConfigurationDict(TypedDict):
    uri: NotRequired[str]
    bucket_owner_account_id: NotRequired[str]
