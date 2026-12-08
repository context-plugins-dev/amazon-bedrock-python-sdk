from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_source_summary import DataSourceSummary, DataSourceSummaryDict


class ListDataSourcesResponse(SdkBaseModel):
    data_source_summaries: list[DataSourceSummary] = Field(alias="dataSourceSummaries")
    """A list of objects, each of which contains information about a data source."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListDataSourcesResponseDict(TypedDict):
    data_source_summaries: list[DataSourceSummaryDict]
    next_token: NotRequired[str]
