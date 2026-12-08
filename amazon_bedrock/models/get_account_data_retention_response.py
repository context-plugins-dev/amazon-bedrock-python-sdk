from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.mode_amazon_bedrock_operations_api import ModeAmazonBedrockOperationsApiOrStr


class GetAccountDataRetentionResponse(SdkBaseModel):
    mode: ModeAmazonBedrockOperationsApiOrStr
    """The data retention mode configured for the account."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The time at which the data retention mode was last updated."""


class GetAccountDataRetentionResponseDict(TypedDict):
    mode: ModeAmazonBedrockOperationsApiOrStr
    updated_at: NotRequired[RFC3339DateTime]
