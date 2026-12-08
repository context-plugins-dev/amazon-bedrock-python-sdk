from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.error_code_flow_failure_event import ErrorCodeFlowFailureEventOrStr


class FlowFailureEvent(SdkBaseModel):
    timestamp: RFC3339DateTime
    """The timestamp when the failure occurred."""

    error_code: ErrorCodeFlowFailureEventOrStr = Field(alias="errorCode")
    """The error code that identifies the type of failure that occurred."""

    error_message: str = Field(alias="errorMessage")
    """A descriptive message that provides details about the failure."""


class FlowFailureEventDict(TypedDict):
    timestamp: RFC3339DateTime
    error_code: ErrorCodeFlowFailureEventOrStr
    error_message: str
