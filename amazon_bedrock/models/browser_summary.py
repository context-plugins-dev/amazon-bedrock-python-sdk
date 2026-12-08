from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_browsers_api import StatusAmazonBedrockBrowsersApiOrStr


class BrowserSummary(SdkBaseModel):
    browser_id: str = Field(alias="browserId")
    """The unique identifier of the browser."""

    browser_arn: str = Field(alias="browserArn")
    """The Amazon Resource Name (ARN) of the browser."""

    name: Optional[str] = UNSET
    """The name of the browser."""

    description: Optional[str] = UNSET
    """The description of the browser."""

    status: StatusAmazonBedrockBrowsersApiOrStr
    """The current status of the browser."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the browser was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp when the browser was last updated."""


class BrowserSummaryDict(TypedDict):
    browser_id: str
    browser_arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    status: StatusAmazonBedrockBrowsersApiOrStr
    created_at: RFC3339DateTime
    last_updated_at: NotRequired[RFC3339DateTime]
