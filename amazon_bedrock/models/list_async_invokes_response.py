from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .async_invoke_summary import AsyncInvokeSummary, AsyncInvokeSummaryDict


class ListAsyncInvokesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""

    async_invoke_summaries: Optional[list[AsyncInvokeSummary]] = Field(default=UNSET, alias="asyncInvokeSummaries")
    """A list of invocation summaries."""


class ListAsyncInvokesResponseDict(TypedDict):
    next_token: NotRequired[str]
    async_invoke_summaries: NotRequired[list[AsyncInvokeSummaryDict]]
