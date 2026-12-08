from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExtractionJob(SdkBaseModel):
    job_id: str = Field(alias="jobId")
    """The unique identifier of the extraction job."""


class ExtractionJobDict(TypedDict):
    job_id: str
