from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_ingestionjobs_api import StatusAmazonBedrockIngestionjobsApiOrStr
from .ingestion_job_statistics import IngestionJobStatistics, IngestionJobStatisticsDict


class IngestionJob(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge for the data ingestion job."""

    data_source_id: str = Field(alias="dataSourceId")
    """The unique identifier of the data source for the data ingestion job."""

    ingestion_job_id: str = Field(alias="ingestionJobId")
    """The unique identifier of the data ingestion job."""

    description: Optional[str] = UNSET
    """The description of the data ingestion job."""

    status: StatusAmazonBedrockIngestionjobsApiOrStr
    """The status of the data ingestion job."""

    statistics: Optional[IngestionJobStatistics] = UNSET
    failure_reasons: Optional[list[str]] = Field(default=UNSET, alias="failureReasons")
    """A list of reasons that the data ingestion job failed."""

    started_at: RFC3339DateTime = Field(alias="startedAt")
    """The time the data ingestion job started. If you stop a data ingestion job, the startedAt time is the time the job
    was started before the job was stopped."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time the data ingestion job was last updated. If you stop a data ingestion job, the updatedAt time is the
    time the job was stopped."""

    text_ready_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="textReadyAt")
    """The time at which all text content in the data ingestion job finished extraction and became available to query.
    This time isn't returned until text extraction is complete for all the documents in the job."""


class IngestionJobDict(TypedDict):
    knowledge_base_id: str
    data_source_id: str
    ingestion_job_id: str
    description: NotRequired[str]
    status: StatusAmazonBedrockIngestionjobsApiOrStr
    statistics: NotRequired[IngestionJobStatisticsDict]
    failure_reasons: NotRequired[list[str]]
    started_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    text_ready_at: NotRequired[RFC3339DateTime]
