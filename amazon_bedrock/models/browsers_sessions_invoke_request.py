from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .browser_action import BrowserAction, BrowserActionDict


class BrowsersSessionsInvokeRequest(SdkBaseModel):
    action: BrowserAction
    """Exactly one member is set."""


class BrowsersSessionsInvokeRequestDict(TypedDict):
    action: BrowserActionDict
