from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_evaluation_summary import BatchEvaluationSummary, BatchEvaluationSummaryDict


class ListBatchEvaluationsResponse(SdkBaseModel):
    batch_evaluations: list[BatchEvaluationSummary] = Field(alias="batchEvaluations")
    """The list of batch evaluation summaries."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListBatchEvaluationsResponseDict(TypedDict):
    batch_evaluations: list[BatchEvaluationSummaryDict]
    next_token: NotRequired[str]
