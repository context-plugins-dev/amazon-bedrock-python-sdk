from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dataset_summary import DatasetSummary, DatasetSummaryDict


class ListDatasetsResponse(SdkBaseModel):
    datasets: list[DatasetSummary]
    """The list of datasets."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results, or null if there are no more results."""


class ListDatasetsResponseDict(TypedDict):
    datasets: list[DatasetSummaryDict]
    next_token: NotRequired[str]
