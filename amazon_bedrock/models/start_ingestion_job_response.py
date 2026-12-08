from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .ingestion_job import IngestionJob, IngestionJobDict


class StartIngestionJobResponse(SdkBaseModel):
    ingestion_job: IngestionJob = Field(alias="ingestionJob")


class StartIngestionJobResponseDict(TypedDict):
    ingestion_job: IngestionJobDict
