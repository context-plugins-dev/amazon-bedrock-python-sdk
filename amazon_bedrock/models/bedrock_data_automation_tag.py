from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockDataAutomationTag(SdkBaseModel):
    key: str
    value: str


class BedrockDataAutomationTagDict(TypedDict):
    key: str
    value: str
