from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_output_config import BedrockAgentcoreOutputConfig, BedrockAgentcoreOutputConfigDict
from .data_source_config import DataSourceConfig, DataSourceConfigDict
from .evaluation_metadata import EvaluationMetadata, EvaluationMetadataDict
from .evaluator import Evaluator, EvaluatorDict
from .insight import Insight, InsightDict


class EvaluationsBatchEvaluateRequest(SdkBaseModel):
    batch_evaluation_name: str = Field(alias="batchEvaluationName")
    """The name of the batch evaluation. Must be unique within your account."""

    evaluators: Optional[list[Evaluator]] = UNSET
    """The list of evaluators to apply during the batch evaluation. Can include both built-in evaluators and custom
    evaluators. Maximum of 10 evaluators."""

    insights: Optional[list[Insight]] = UNSET
    """The list of insight analyses to run against sessions during the batch evaluation. Maximum of 10 insights."""

    data_source_config: DataSourceConfig = Field(alias="dataSourceConfig")
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, the service ignores the request, but does not return an error."""

    evaluation_metadata: Optional[EvaluationMetadata] = Field(default=UNSET, alias="evaluationMetadata")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to associate with the batch evaluation."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the KMS key used to encrypt evaluation data. If provided, customer data is encrypted at rest with the
    specified key."""

    description: Optional[str] = UNSET
    """The description of the batch evaluation."""

    output_config: Optional[BedrockAgentcoreOutputConfig] = Field(default=UNSET, alias="outputConfig")
    """Exactly one member is set."""


class EvaluationsBatchEvaluateRequestDict(TypedDict):
    batch_evaluation_name: str
    evaluators: NotRequired[list[EvaluatorDict]]
    insights: NotRequired[list[InsightDict]]
    data_source_config: DataSourceConfigDict
    client_token: NotRequired[str]
    evaluation_metadata: NotRequired[EvaluationMetadataDict]
    tags: NotRequired[dict[str, str]]
    kms_key_arn: NotRequired[str]
    description: NotRequired[str]
    output_config: NotRequired[BedrockAgentcoreOutputConfigDict]
