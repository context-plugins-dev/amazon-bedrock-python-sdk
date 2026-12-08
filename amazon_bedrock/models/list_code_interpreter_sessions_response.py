from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_interpreter_session_summary import CodeInterpreterSessionSummary, CodeInterpreterSessionSummaryDict


class ListCodeInterpreterSessionsResponse(SdkBaseModel):
    items: list[CodeInterpreterSessionSummary]
    """The list of code interpreter sessions that match the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token to use in a subsequent ListCodeInterpreterSessions request to get the next set of results."""


class ListCodeInterpreterSessionsResponseDict(TypedDict):
    items: list[CodeInterpreterSessionSummaryDict]
    next_token: NotRequired[str]
