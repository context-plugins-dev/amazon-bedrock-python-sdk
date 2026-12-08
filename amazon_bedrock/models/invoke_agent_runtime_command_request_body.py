from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvokeAgentRuntimeCommandRequestBody(SdkBaseModel):
    command: str
    """The shell command to execute on the agent runtime. This command is executed in the runtime environment and its
    output is streamed back to the caller."""

    timeout: Optional[int] = UNSET
    """The maximum duration in seconds to wait for the command to complete. If the command execution exceeds this
    timeout, it will be terminated. Default is 300 seconds. Minimum is 1 second. Maximum is 3600 seconds."""


class InvokeAgentRuntimeCommandRequestBodyDict(TypedDict):
    command: str
    timeout: NotRequired[int]
