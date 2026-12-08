from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_interpreter_stream_output import CodeInterpreterStreamOutput, CodeInterpreterStreamOutputDict


class InvokeCodeInterpreterResponse(SdkBaseModel):
    session_id: Optional[str] = Field(default=UNSET, alias="sessionId")
    """The identifier of the code interpreter session."""

    stream: CodeInterpreterStreamOutput
    """Exactly one member is set."""


class InvokeCodeInterpreterResponseDict(TypedDict):
    session_id: NotRequired[str]
    stream: CodeInterpreterStreamOutputDict
