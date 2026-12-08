from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class StartCodeInterpreterSessionResponse(SdkBaseModel):
    code_interpreter_identifier: str = Field(alias="codeInterpreterIdentifier")
    """The identifier of the code interpreter."""

    session_id: str = Field(alias="sessionId")
    """The unique identifier of the created code interpreter session."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the code interpreter session was created."""


class StartCodeInterpreterSessionResponseDict(TypedDict):
    code_interpreter_identifier: str
    session_id: str
    created_at: RFC3339DateTime
