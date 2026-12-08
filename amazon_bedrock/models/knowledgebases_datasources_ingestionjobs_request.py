from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ingestion_job_filter import IngestionJobFilter, IngestionJobFilterDict
from .ingestion_job_sort_by import IngestionJobSortBy, IngestionJobSortByDict


class KnowledgebasesDatasourcesIngestionjobsRequest(SdkBaseModel):
    filters: Optional[list[IngestionJobFilter]] = UNSET
    """Contains information about the filters for filtering the data."""

    sort_by: Optional[IngestionJobSortBy] = Field(default=UNSET, alias="sortBy")
    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """The maximum number of results to return in the response. If the total number of results is greater than this
    value, use the token returned in the response in the nextToken field when making another request to return the next
    batch of results."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, enter the token
    returned in the nextToken field in the response in this field to return the next batch of results."""


class KnowledgebasesDatasourcesIngestionjobsRequestDict(TypedDict):
    filters: NotRequired[list[IngestionJobFilterDict]]
    sort_by: NotRequired[IngestionJobSortByDict]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
