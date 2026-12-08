from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class BedrockDataAutomationValidationExceptionField(SdkBaseModel):
    name: str
    message: str


class BedrockDataAutomationValidationExceptionFieldDict(TypedDict):
    name: str
    message: str
