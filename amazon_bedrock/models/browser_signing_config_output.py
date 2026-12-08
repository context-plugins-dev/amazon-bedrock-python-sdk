from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BrowserSigningConfigOutput(SdkBaseModel):
    enabled: bool
    """Indicates whether browser signing is currently enabled for cryptographic agent identification using HTTP message
    signatures."""


class BrowserSigningConfigOutputDict(TypedDict):
    enabled: bool
