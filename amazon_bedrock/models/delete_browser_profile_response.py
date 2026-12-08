from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_delete_browser_profile_response import StatusDeleteBrowserProfileResponseOrStr


class DeleteBrowserProfileResponse(SdkBaseModel):
    profile_id: str = Field(alias="profileId")
    """The unique identifier of the deleted browser profile."""

    profile_arn: str = Field(alias="profileArn")
    """The Amazon Resource Name (ARN) of the deleted browser profile."""

    status: StatusDeleteBrowserProfileResponseOrStr
    """The current status of the browser profile deletion."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the browser profile was last updated."""

    last_saved_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastSavedAt")
    """The timestamp when browser session data was last saved to this profile before deletion."""


class DeleteBrowserProfileResponseDict(TypedDict):
    profile_id: str
    profile_arn: str
    status: StatusDeleteBrowserProfileResponseOrStr
    last_updated_at: RFC3339DateTime
    last_saved_at: NotRequired[RFC3339DateTime]
