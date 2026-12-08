from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .retrieve_and_generate_stream_response_output import (
    RetrieveAndGenerateStreamResponseOutput,
    RetrieveAndGenerateStreamResponseOutputDict,
)


class RetrieveAndGenerateStreamResponse(SdkBaseModel):
    stream: RetrieveAndGenerateStreamResponseOutput
    """Exactly one member is set."""

    session_id: str = Field(alias="sessionId")
    """The session ID."""


class RetrieveAndGenerateStreamResponseDict(TypedDict):
    stream: RetrieveAndGenerateStreamResponseOutputDict
    session_id: str
