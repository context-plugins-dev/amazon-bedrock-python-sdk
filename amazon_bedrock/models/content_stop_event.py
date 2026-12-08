from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_content_stop_event import StatusContentStopEventOrStr


class ContentStopEvent(SdkBaseModel):
    exit_code: int = Field(alias="exitCode")
    """The exit code returned by the executed command. An exit code of 0 indicates successful execution, -1 indicates a
    platform error, and values greater than 0 indicate command-specific errors."""

    status: StatusContentStopEventOrStr
    """The final status of the command execution. Valid values are COMPLETED for successful completion or TIMED_OUT if
    the command exceeded the specified timeout."""


class ContentStopEventDict(TypedDict):
    exit_code: int
    status: StatusContentStopEventOrStr
