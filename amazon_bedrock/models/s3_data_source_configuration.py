from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class S3DataSourceConfiguration(SdkBaseModel):
    bucket_arn: str = Field(alias="bucketArn")
    """The Amazon Resource Name (ARN) of the S3 bucket that contains your data."""

    inclusion_prefixes: Optional[list[str]] = Field(default=UNSET, alias="inclusionPrefixes")
    """A list of S3 prefixes to include certain files or content. For more information, see Organizing objects using
    prefixes."""

    bucket_owner_account_id: Optional[str] = Field(default=UNSET, alias="bucketOwnerAccountId")
    """The account ID for the owner of the S3 bucket."""


class S3DataSourceConfigurationDict(TypedDict):
    bucket_arn: str
    inclusion_prefixes: NotRequired[list[str]]
    bucket_owner_account_id: NotRequired[str]
