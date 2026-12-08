from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .invoke_agent_runtime_command_stream_output import (
    InvokeAgentRuntimeCommandStreamOutput,
    InvokeAgentRuntimeCommandStreamOutputDict,
)


class InvokeAgentRuntimeCommandResponse(SdkBaseModel):
    runtime_session_id: Optional[str] = Field(default=UNSET, alias="runtimeSessionId")
    """The unique identifier of the runtime session in which the command was executed."""

    trace_id: Optional[str] = Field(default=UNSET, alias="traceId")
    """The trace identifier for request tracking."""

    trace_parent: Optional[str] = Field(default=UNSET, alias="traceParent")
    """The parent trace information for distributed tracing."""

    trace_state: Optional[str] = Field(default=UNSET, alias="traceState")
    """The trace state information for distributed tracing."""

    baggage: Optional[str] = UNSET
    """Additional context information for distributed tracing."""

    content_type: str = Field(alias="contentType")
    """The MIME type of the response data. This indicates how to interpret the response data. Common values include
    application/json for JSON data."""

    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """The HTTP status code of the response. A status code of 200 indicates a successful operation. Other status codes
    indicate various error conditions."""

    stream: InvokeAgentRuntimeCommandStreamOutput
    """Exactly one member is set."""


class InvokeAgentRuntimeCommandResponseDict(TypedDict):
    runtime_session_id: NotRequired[str]
    trace_id: NotRequired[str]
    trace_parent: NotRequired[str]
    trace_state: NotRequired[str]
    baggage: NotRequired[str]
    content_type: str
    status_code: NotRequired[int]
    stream: InvokeAgentRuntimeCommandStreamOutputDict
