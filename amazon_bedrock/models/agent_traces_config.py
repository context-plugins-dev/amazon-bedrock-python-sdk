from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .batch_evaluation_trace_config import BatchEvaluationTraceConfig, BatchEvaluationTraceConfigDict
from .cloud_watch_logs_trace_config import CloudWatchLogsTraceConfig, CloudWatchLogsTraceConfigDict
from .online_evaluation_trace_config import OnlineEvaluationTraceConfig, OnlineEvaluationTraceConfigDict


class AgentTracesConfig(SdkBaseModel):
    """Exactly one member is set."""

    session_spans: Optional[list[dict[str, Any]]] = Field(default=UNSET, alias="sessionSpans")
    """Agent traces provided as inline session spans in OpenTelemetry format."""

    cloudwatch_logs: Optional[CloudWatchLogsTraceConfig] = Field(default=UNSET, alias="cloudwatchLogs")
    batch_evaluation: Optional[BatchEvaluationTraceConfig] = Field(default=UNSET, alias="batchEvaluation")
    online_evaluation: Optional[OnlineEvaluationTraceConfig] = Field(default=UNSET, alias="onlineEvaluation")


class AgentTracesConfigDict(TypedDict):
    session_spans: NotRequired[list[dict[str, Any]]]
    cloudwatch_logs: NotRequired[CloudWatchLogsTraceConfigDict]
    batch_evaluation: NotRequired[BatchEvaluationTraceConfigDict]
    online_evaluation: NotRequired[OnlineEvaluationTraceConfigDict]
