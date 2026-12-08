from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.stop_reason_amazon_bedrock_harnesses_api import StopReasonAmazonBedrockHarnessesApiOrStr


class HarnessMessageStopEvent(SdkBaseModel):
    stop_reason: StopReasonAmazonBedrockHarnessesApiOrStr = Field(alias="stopReason")
    """The reason the agent stopped generating."""


class HarnessMessageStopEventDict(TypedDict):
    stop_reason: StopReasonAmazonBedrockHarnessesApiOrStr
