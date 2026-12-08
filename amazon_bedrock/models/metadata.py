from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .usage import Usage, UsageDict


class Metadata(SdkBaseModel):
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """In the final response, startTime is the start time of the agent invocation operation."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """In the final response, endTime is the end time of the agent invocation operation."""

    total_time_ms: Optional[int] = Field(default=UNSET, alias="totalTimeMs")
    """The total execution time for the specific invocation being processed (model, knowledge base, guardrail, agent
    collaborator, or code interpreter). It represents how long the individual invocation took."""

    operation_total_time_ms: Optional[int] = Field(default=UNSET, alias="operationTotalTimeMs")
    """The total time it took for the agent to complete execution. This field is only set for the final response."""

    client_request_id: Optional[str] = Field(default=UNSET, alias="clientRequestId")
    """A unique identifier associated with the downstream invocation. This ID can be used for tracing, debugging, and
    identifying specific invocations in customer logs or systems."""

    usage: Optional[Usage] = UNSET


class MetadataDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    total_time_ms: NotRequired[int]
    operation_total_time_ms: NotRequired[int]
    client_request_id: NotRequired[str]
    usage: NotRequired[UsageDict]
