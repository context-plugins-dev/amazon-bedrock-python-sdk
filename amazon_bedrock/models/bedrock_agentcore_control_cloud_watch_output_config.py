from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.result_destination import ResultDestinationOrStr


class BedrockAgentcoreControlCloudWatchOutputConfig(SdkBaseModel):
    log_group_name: Optional[str] = Field(default=UNSET, alias="logGroupName")
    """The name of the CloudWatch log group where evaluation results will be written. An existing log group is used
    as-is; otherwise the service creates it, which requires the evaluation execution role to grant logs:CreateLogGroup
    on the log group. Don't specify this value when resultDestination is SOURCE_LOG_GROUP. The name can't be under the
    service-reserved /aws/bedrock-agentcore/evaluations/ namespace, apart from this configuration's own service-managed
    default group."""

    metrics_namespace: Optional[str] = Field(default=UNSET, alias="metricsNamespace")
    """The CloudWatch metrics namespace where evaluation result metrics are published. If you omit this value, the
    service publishes metrics to Bedrock-AgentCore/Evaluations. This value can't begin with AWS/."""

    result_destination: Optional[ResultDestinationOrStr] = Field(default=UNSET, alias="resultDestination")
    """The destination where evaluation results are written. Valid values: DEDICATED_LOG_GROUP (default) – Writes
    results to a dedicated result log group. SOURCE_LOG_GROUP – Writes results back to the log group that the agent
    traces were read from. If you use this value, don't specify logGroupName."""


class BedrockAgentcoreControlCloudWatchOutputConfigDict(TypedDict):
    log_group_name: NotRequired[str]
    metrics_namespace: NotRequired[str]
    result_destination: NotRequired[ResultDestinationOrStr]
