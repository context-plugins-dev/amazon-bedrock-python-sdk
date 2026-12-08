from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_summary import HarnessSummary, HarnessSummaryDict


class ListHarnessesResponse(SdkBaseModel):
    harnesses: list[HarnessSummary]
    """The list of harness summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results."""


class ListHarnessesResponseDict(TypedDict):
    harnesses: list[HarnessSummaryDict]
    next_token: NotRequired[str]
