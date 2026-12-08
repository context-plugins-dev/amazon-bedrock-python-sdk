from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.session_status_end_session_response import SessionStatusEndSessionResponseOrStr


class EndSessionResponse(SdkBaseModel):
    session_id: str = Field(alias="sessionId")
    """The unique identifier of the session you ended."""

    session_arn: str = Field(alias="sessionArn")
    """The Amazon Resource Name (ARN) of the session you ended."""

    session_status: SessionStatusEndSessionResponseOrStr = Field(alias="sessionStatus")
    """The current status of the session you ended."""


class EndSessionResponseDict(TypedDict):
    session_id: str
    session_arn: str
    session_status: SessionStatusEndSessionResponseOrStr
