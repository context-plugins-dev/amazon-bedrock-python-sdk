from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockDataAutomationRuntimeTag(SdkBaseModel):
    key: str
    value: str


class BedrockDataAutomationRuntimeTagDict(TypedDict):
    key: str
    value: str
