from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .imported_model_summary import ImportedModelSummary, ImportedModelSummaryDict


class ListImportedModelsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""

    model_summaries: Optional[list[ImportedModelSummary]] = Field(default=UNSET, alias="modelSummaries")
    """Model summaries."""


class ListImportedModelsResponseDict(TypedDict):
    next_token: NotRequired[str]
    model_summaries: NotRequired[list[ImportedModelSummaryDict]]
