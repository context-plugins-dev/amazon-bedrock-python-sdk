from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_ingestionjobs_api import StatusAmazonBedrockIngestionjobsApiOrStr
from .ingestion_job_statistics import IngestionJobStatistics, IngestionJobStatisticsDict


class IngestionJobSummary(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base for the data ingestion job."""

    data_source_id: str = Field(alias="dataSourceId")
    """The unique identifier of the data source for the data ingestion job."""

    ingestion_job_id: str = Field(alias="ingestionJobId")
    """The unique identifier of the data ingestion job."""

    description: Optional[str] = UNSET
    """The description of the data ingestion job."""

    status: StatusAmazonBedrockIngestionjobsApiOrStr
    """The status of the data ingestion job."""

    started_at: RFC3339DateTime = Field(alias="startedAt")
    """The time the data ingestion job started."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time the data ingestion job was last updated."""

    text_ready_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="textReadyAt")
    """The time at which all text content in the data ingestion job finished extraction and became available to query.
    This time isn't returned until text extraction is complete for all the documents in the job."""

    statistics: Optional[IngestionJobStatistics] = UNSET


class IngestionJobSummaryDict(TypedDict):
    knowledge_base_id: str
    data_source_id: str
    ingestion_job_id: str
    description: NotRequired[str]
    status: StatusAmazonBedrockIngestionjobsApiOrStr
    started_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    text_ready_at: NotRequired[RFC3339DateTime]
    statistics: NotRequired[IngestionJobStatisticsDict]
