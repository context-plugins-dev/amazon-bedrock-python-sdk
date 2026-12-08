from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.error_code import ErrorCodeOrStr


class NodeFailureEvent(SdkBaseModel):
    node_name: str = Field(alias="nodeName")
    """The name of the node where the failure occurred."""

    timestamp: RFC3339DateTime
    """The timestamp when the node failure occurred."""

    error_code: ErrorCodeOrStr = Field(alias="errorCode")
    """The error code that identifies the type of failure that occurred at the node."""

    error_message: str = Field(alias="errorMessage")
    """A descriptive message that provides details about the node failure."""


class NodeFailureEventDict(TypedDict):
    node_name: str
    timestamp: RFC3339DateTime
    error_code: ErrorCodeOrStr
    error_message: str
