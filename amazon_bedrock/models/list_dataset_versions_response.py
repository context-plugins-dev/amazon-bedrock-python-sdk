from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .dataset_version_summary import DatasetVersionSummary, DatasetVersionSummaryDict


class ListDatasetVersionsResponse(SdkBaseModel):
    versions: list[DatasetVersionSummary]
    """The list of published dataset versions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next page of results, or null if there are no more results."""


class ListDatasetVersionsResponseDict(TypedDict):
    versions: list[DatasetVersionSummaryDict]
    next_token: NotRequired[str]
