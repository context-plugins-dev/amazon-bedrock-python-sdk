from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BrowserSigningConfigInput(SdkBaseModel):
    enabled: bool
    """Specifies whether browser signing is enabled. When enabled, the browser will cryptographically sign HTTP requests
    to identify itself as an AI agent to bot control vendors."""


class BrowserSigningConfigInputDict(TypedDict):
    enabled: bool
