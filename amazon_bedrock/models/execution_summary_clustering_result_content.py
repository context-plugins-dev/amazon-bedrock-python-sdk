from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .execution_summary_cluster import ExecutionSummaryCluster, ExecutionSummaryClusterDict


class ExecutionSummaryClusteringResultContent(SdkBaseModel):
    execution_summaries: list[ExecutionSummaryCluster] = Field(alias="executionSummaries")
    """The list of execution summary clusters identified across analyzed sessions."""


class ExecutionSummaryClusteringResultContentDict(TypedDict):
    execution_summaries: list[ExecutionSummaryClusterDict]
