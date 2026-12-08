from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .ingestion_job import IngestionJob, IngestionJobDict


class GetIngestionJobResponse(SdkBaseModel):
    ingestion_job: IngestionJob = Field(alias="ingestionJob")


class GetIngestionJobResponseDict(TypedDict):
    ingestion_job: IngestionJobDict
