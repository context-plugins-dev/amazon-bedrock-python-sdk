from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_browsers_api import StatusAmazonBedrockBrowsersApiOrStr


class CreateBrowserResponse(SdkBaseModel):
    browser_id: str = Field(alias="browserId")
    """The unique identifier of the created browser."""

    browser_arn: str = Field(alias="browserArn")
    """The Amazon Resource Name (ARN) of the created browser."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the browser was created."""

    status: StatusAmazonBedrockBrowsersApiOrStr
    """The current status of the browser."""


class CreateBrowserResponseDict(TypedDict):
    browser_id: str
    browser_arn: str
    created_at: RFC3339DateTime
    status: StatusAmazonBedrockBrowsersApiOrStr
