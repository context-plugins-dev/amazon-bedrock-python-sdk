from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_config import S3Config, S3ConfigDict


class CloudWatchConfig(SdkBaseModel):
    log_group_name: str = Field(alias="logGroupName")
    """The log group name."""

    role_arn: str = Field(alias="roleArn")
    """The role Amazon Resource Name (ARN)."""

    large_data_delivery_s3_config: Optional[S3Config] = Field(default=UNSET, alias="largeDataDeliveryS3Config")


class CloudWatchConfigDict(TypedDict):
    log_group_name: str
    role_arn: str
    large_data_delivery_s3_config: NotRequired[S3ConfigDict]
