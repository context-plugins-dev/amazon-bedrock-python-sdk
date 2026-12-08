from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_browser_profiles_api import StatusAmazonBedrockBrowserProfilesApiOrStr


class BrowserProfileSummary(SdkBaseModel):
    profile_id: str = Field(alias="profileId")
    """The unique identifier of the browser profile."""

    profile_arn: str = Field(alias="profileArn")
    """The Amazon Resource Name (ARN) of the browser profile."""

    name: str
    """The name of the browser profile."""

    description: Optional[str] = UNSET
    """The description of the browser profile."""

    status: StatusAmazonBedrockBrowserProfilesApiOrStr
    """The current status of the browser profile. Possible values include READY, SAVING, DELETING, and DELETED."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the browser profile was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the browser profile was last updated."""

    last_saved_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastSavedAt")
    """The timestamp when browser session data was last saved to this profile."""

    last_saved_browser_session_id: Optional[str] = Field(default=UNSET, alias="lastSavedBrowserSessionId")
    """The identifier of the browser session from which data was last saved to this profile."""

    last_saved_browser_id: Optional[str] = Field(default=UNSET, alias="lastSavedBrowserId")
    """The identifier of the browser from which data was last saved to this profile."""


class BrowserProfileSummaryDict(TypedDict):
    profile_id: str
    profile_arn: str
    name: str
    description: NotRequired[str]
    status: StatusAmazonBedrockBrowserProfilesApiOrStr
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    last_saved_at: NotRequired[RFC3339DateTime]
    last_saved_browser_session_id: NotRequired[str]
    last_saved_browser_id: NotRequired[str]
