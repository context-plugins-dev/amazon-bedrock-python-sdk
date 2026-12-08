from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ab_test_summary import AbTestSummary, AbTestSummaryDict


class ListAbTestsResponse(SdkBaseModel):
    ab_tests: list[AbTestSummary] = Field(alias="abTests")
    """The list of A/B test summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListAbTestsResponseDict(TypedDict):
    ab_tests: list[AbTestSummaryDict]
    next_token: NotRequired[str]
