from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_delete_browser_response import StatusDeleteBrowserResponseOrStr


class DeleteBrowserResponse(SdkBaseModel):
    browser_id: str = Field(alias="browserId")
    """The unique identifier of the deleted browser."""

    status: StatusDeleteBrowserResponseOrStr
    """The current status of the browser deletion."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the browser was last updated."""


class DeleteBrowserResponseDict(TypedDict):
    browser_id: str
    status: StatusDeleteBrowserResponseOrStr
    last_updated_at: RFC3339DateTime
