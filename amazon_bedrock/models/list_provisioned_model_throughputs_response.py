from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .provisioned_model_summary import ProvisionedModelSummary, ProvisionedModelSummaryDict


class ListProvisionedModelThroughputsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If there are more results than the number you specified in the maxResults field, this value is returned. To see
    the next batch of results, include this value in the nextToken field in another list request."""

    provisioned_model_summaries: Optional[list[ProvisionedModelSummary]] = Field(
        default=UNSET, alias="provisionedModelSummaries"
    )
    """A list of summaries, one for each Provisioned Throughput in the response."""


class ListProvisionedModelThroughputsResponseDict(TypedDict):
    next_token: NotRequired[str]
    provisioned_model_summaries: NotRequired[list[ProvisionedModelSummaryDict]]
