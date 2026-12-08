from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InvokeAgentRuntimeResponse(SdkBaseModel):
    runtime_session_id: Optional[str] = Field(default=UNSET, alias="runtimeSessionId")
    """The identifier of the runtime session."""

    session_endpoint_url: Optional[str] = Field(default=UNSET, alias="sessionEndpointUrl")
    """The HTTPS endpoint that addresses this runtime session directly. This value is returned only when the agent
    runtime is configured with allowed ports and direct runtime access is available for the session. If this value is
    not present, use InvokeAgentRuntime to communicate with the session."""

    mcp_session_id: Optional[str] = Field(default=UNSET, alias="mcpSessionId")
    """The identifier of the MCP session."""

    mcp_protocol_version: Optional[str] = Field(default=UNSET, alias="mcpProtocolVersion")
    """The version of the MCP protocol being used."""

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

    response: Optional[str] = UNSET
    """The response data from the agent runtime. The format of this data depends on the specific agent configuration and
    the requested accept type. For most agents, this is a JSON object containing the agent's response to the user's
    request."""

    status_code: Optional[int] = Field(default=UNSET, alias="statusCode")
    """The HTTP status code of the response. A status code of 200 indicates a successful operation. Other status codes
    indicate various error conditions."""


class InvokeAgentRuntimeResponseDict(TypedDict):
    runtime_session_id: NotRequired[str]
    session_endpoint_url: NotRequired[str]
    mcp_session_id: NotRequired[str]
    mcp_protocol_version: NotRequired[str]
    trace_id: NotRequired[str]
    trace_parent: NotRequired[str]
    trace_state: NotRequired[str]
    baggage: NotRequired[str]
    content_type: str
    response: NotRequired[str]
    status_code: NotRequired[int]
