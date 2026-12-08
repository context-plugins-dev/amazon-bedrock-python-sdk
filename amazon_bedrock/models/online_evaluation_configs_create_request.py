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
from .evaluator_reference import EvaluatorReference, EvaluatorReferenceDict
from .insight import Insight, InsightDict
from .rule import Rule, RuleDict


class OnlineEvaluationConfigsCreateRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    online_evaluation_config_name: str = Field(alias="onlineEvaluationConfigName")
    """The name of the online evaluation configuration. Must be unique within your account."""

    description: Optional[str] = UNSET
    """The description of the online evaluation configuration that explains its monitoring purpose and scope."""

    rule: Rule
    data_source_config: BedrockAgentcoreControlDataSourceConfig = Field(alias="dataSourceConfig")
    """Exactly one member is set."""

    evaluators: Optional[list[EvaluatorReference]] = UNSET
    """The list of evaluators to apply during online evaluation. Can include both built-in evaluators and custom
    evaluators created with CreateEvaluator."""

    insights: Optional[list[Insight]] = UNSET
    """The list of insight types to run against agent sessions."""

    clustering_config: Optional[ClusteringConfig] = Field(default=UNSET, alias="clusteringConfig")
    output_config: Optional[BedrockAgentcoreControlOutputConfig] = Field(default=UNSET, alias="outputConfig")
    evaluation_execution_role_arn: str = Field(alias="evaluationExecutionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that grants permissions to read from CloudWatch logs, write
    evaluation results, and invoke Amazon Bedrock models for evaluation. If the configuration references evaluators
    encrypted with a customer managed KMS key, this role must also have kms:Decrypt permission on the KMS key. The
    service validates this permission at configuration creation time. For more information, see Encryption at rest for
    AgentCore Evaluations."""

    enable_on_create: bool = Field(alias="enableOnCreate")
    """Whether to enable the online evaluation configuration immediately upon creation. If true, evaluation begins
    automatically."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to an AgentCore Online Evaluation Config. Tags enable you to categorize
    your resources in different ways, for example, by purpose, owner, or environment."""


class OnlineEvaluationConfigsCreateRequestDict(TypedDict):
    client_token: NotRequired[str]
    online_evaluation_config_name: str
    description: NotRequired[str]
    rule: RuleDict
    data_source_config: BedrockAgentcoreControlDataSourceConfigDict
    evaluators: NotRequired[list[EvaluatorReferenceDict]]
    insights: NotRequired[list[InsightDict]]
    clustering_config: NotRequired[ClusteringConfigDict]
    output_config: NotRequired[BedrockAgentcoreControlOutputConfigDict]
    evaluation_execution_role_arn: str
    enable_on_create: bool
    tags: NotRequired[dict[str, str]]
