from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .extraction_job import ExtractionJob, ExtractionJobDict


class MemoriesExtractionJobsStartRequest(SdkBaseModel):
    extraction_job: ExtractionJob = Field(alias="extractionJob")
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotent processing of the request."""


class MemoriesExtractionJobsStartRequestDict(TypedDict):
    extraction_job: ExtractionJobDict
    client_token: NotRequired[str]
