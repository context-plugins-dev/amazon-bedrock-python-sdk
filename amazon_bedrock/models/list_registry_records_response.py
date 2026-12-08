from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_registry_record_summary import (
    BedrockAgentcoreControlRegistryRecordSummary,
    BedrockAgentcoreControlRegistryRecordSummaryDict,
)


class ListRegistryRecordsResponse(SdkBaseModel):
    registry_records: list[BedrockAgentcoreControlRegistryRecordSummary] = Field(alias="registryRecords")
    """The list of registry record summaries. For details about the fields in each summary, see the
    RegistryRecordSummary data type."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListRegistryRecordsResponseDict(TypedDict):
    registry_records: list[BedrockAgentcoreControlRegistryRecordSummaryDict]
    next_token: NotRequired[str]
