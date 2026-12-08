from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .inline_agent_response_stream import InlineAgentResponseStream, InlineAgentResponseStreamDict


class InvokeInlineAgentResponse(SdkBaseModel):
    completion: InlineAgentResponseStream
    """Exactly one member is set."""

    content_type: str = Field(alias="contentType")
    """The MIME type of the input data in the request. The default value is application/json."""

    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session with the agent."""


class InvokeInlineAgentResponseDict(TypedDict):
    completion: InlineAgentResponseStreamDict
    content_type: str
    session_id: str
