from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agent_runtime_response_stream import (
    BedrockAgentRuntimeResponseStream,
    BedrockAgentRuntimeResponseStreamDict,
)


class InvokeAgentResponse(SdkBaseModel):
    completion: BedrockAgentRuntimeResponseStream
    """Exactly one member is set."""

    content_type: str = Field(alias="contentType")
    """The MIME type of the input data in the request. The default value is application/json."""

    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session with the agent."""

    memory_id: Optional[str] = Field(default=UNSET, alias="memoryId")
    """The unique identifier of the agent memory."""


class InvokeAgentResponseDict(TypedDict):
    completion: BedrockAgentRuntimeResponseStreamDict
    content_type: str
    session_id: str
    memory_id: NotRequired[str]
