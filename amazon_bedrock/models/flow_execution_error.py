from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.error import ErrorOrStr


class FlowExecutionError(SdkBaseModel):
    node_name: Optional[str] = Field(default=UNSET, alias="nodeName")
    """The name of the node in the flow where the error occurred (if applicable)."""

    error: Optional[ErrorOrStr] = UNSET
    """The error code for the type of error that occurred."""

    message: Optional[str] = UNSET
    """A descriptive message that provides details about the error."""


class FlowExecutionErrorDict(TypedDict):
    node_name: NotRequired[str]
    error: NotRequired[ErrorOrStr]
    message: NotRequired[str]
