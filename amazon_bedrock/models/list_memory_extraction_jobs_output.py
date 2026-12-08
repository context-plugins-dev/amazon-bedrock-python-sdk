from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .extraction_job_metadata import ExtractionJobMetadata, ExtractionJobMetadataDict


class ListMemoryExtractionJobsOutput(SdkBaseModel):
    jobs: list[ExtractionJobMetadata]
    """List of extraction job metadata matching the specified criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Token to retrieve the next page of results, if available."""


class ListMemoryExtractionJobsOutputDict(TypedDict):
    jobs: list[ExtractionJobMetadataDict]
    next_token: NotRequired[str]
