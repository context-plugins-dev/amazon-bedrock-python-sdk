from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class StopCodeInterpreterSessionResponse(SdkBaseModel):
    code_interpreter_identifier: str = Field(alias="codeInterpreterIdentifier")
    """The identifier of the code interpreter."""

    session_id: str = Field(alias="sessionId")
    """The identifier of the code interpreter session."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the code interpreter session was last updated."""


class StopCodeInterpreterSessionResponseDict(TypedDict):
    code_interpreter_identifier: str
    session_id: str
    last_updated_at: RFC3339DateTime
