from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_data_source_config import (
    BedrockAgentcoreControlDataSourceConfig,
    BedrockAgentcoreControlDataSourceConfigDict,
)
from .bedrock_agentcore_control_output_config import (
    BedrockAgentcoreControlOutputConfig,
    BedrockAgentcoreControlOutputConfigDict,
)
from .clustering_config import ClusteringConfig, ClusteringConfigDict
from .enums.execution_status_online_evaluation_configs_request import ExecutionStatusOnlineEvaluationConfigsRequestOrStr
from .evaluator_reference import EvaluatorReference, EvaluatorReferenceDict
from .insight import Insight, InsightDict
from .rule import Rule, RuleDict


class OnlineEvaluationConfigsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    description: Optional[str] = UNSET
    """The updated description of the online evaluation configuration."""

    rule: Optional[Rule] = UNSET
    data_source_config: Optional[BedrockAgentcoreControlDataSourceConfig] = Field(
        default=UNSET, alias="dataSourceConfig"
    )
    """Exactly one member is set."""

    evaluators: Optional[list[EvaluatorReference]] = UNSET
    """The updated list of evaluators to apply during online evaluation."""

    insights: Optional[list[Insight]] = UNSET
    """The updated list of insight types to run against agent sessions."""

    clustering_config: Optional[ClusteringConfig] = Field(default=UNSET, alias="clusteringConfig")
    output_config: Optional[BedrockAgentcoreControlOutputConfig] = Field(default=UNSET, alias="outputConfig")
    evaluation_execution_role_arn: Optional[str] = Field(default=UNSET, alias="evaluationExecutionRoleArn")
    """The updated Amazon Resource Name (ARN) of the IAM role used for evaluation execution."""

    execution_status: Optional[ExecutionStatusOnlineEvaluationConfigsRequestOrStr] = Field(
        default=UNSET, alias="executionStatus"
    )
    """The updated execution status to enable or disable the online evaluation."""


class OnlineEvaluationConfigsRequestDict(TypedDict):
    client_token: NotRequired[str]
    description: NotRequired[str]
    rule: NotRequired[RuleDict]
    data_source_config: NotRequired[BedrockAgentcoreControlDataSourceConfigDict]
    evaluators: NotRequired[list[EvaluatorReferenceDict]]
    insights: NotRequired[list[InsightDict]]
    clustering_config: NotRequired[ClusteringConfigDict]
    output_config: NotRequired[BedrockAgentcoreControlOutputConfigDict]
    evaluation_execution_role_arn: NotRequired[str]
    execution_status: NotRequired[ExecutionStatusOnlineEvaluationConfigsRequestOrStr]
