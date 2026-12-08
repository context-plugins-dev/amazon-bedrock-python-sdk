from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .code_interpreter_summary import CodeInterpreterSummary, CodeInterpreterSummaryDict


class ListCodeInterpretersResponse(SdkBaseModel):
    code_interpreter_summaries: list[CodeInterpreterSummary] = Field(alias="codeInterpreterSummaries")
    """The list of code interpreter summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """A token to retrieve the next page of results."""


class ListCodeInterpretersResponseDict(TypedDict):
    code_interpreter_summaries: list[CodeInterpreterSummaryDict]
    next_token: NotRequired[str]
