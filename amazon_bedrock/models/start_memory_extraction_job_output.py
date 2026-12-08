from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StartMemoryExtractionJobOutput(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """Extraction Job ID that was attempted to start."""


class StartMemoryExtractionJobOutputDict(TypedDict):
    job_id: str
