from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .browser_action_result import BrowserActionResult, BrowserActionResultDict


class InvokeBrowserResponse(SdkBaseModel):
    result: BrowserActionResult
    """Exactly one member is set."""

    session_id: str = Field(alias="sessionId")
    """The unique identifier of the browser session on which the action was performed."""


class InvokeBrowserResponseDict(TypedDict):
    result: BrowserActionResultDict
    session_id: str
