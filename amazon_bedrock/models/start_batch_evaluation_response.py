from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_output_config import BedrockAgentcoreOutputConfig, BedrockAgentcoreOutputConfigDict
from .enums.status_start_batch_evaluation_response import StatusStartBatchEvaluationResponseOrStr
from .evaluator import Evaluator, EvaluatorDict
from .insight import Insight, InsightDict


class StartBatchEvaluationResponse(SdkBaseModel):
    batch_evaluation_id: str = Field(alias="batchEvaluationId")
    """The unique identifier of the created batch evaluation."""

    batch_evaluation_arn: str = Field(alias="batchEvaluationArn")
    """The Amazon Resource Name (ARN) of the created batch evaluation."""

    batch_evaluation_name: str = Field(alias="batchEvaluationName")
    """The name of the batch evaluation."""

    evaluators: Optional[list[Evaluator]] = UNSET
    """The list of evaluators applied during the batch evaluation."""

    insights: Optional[list[Insight]] = UNSET
    """The list of insight analyses applied during the batch evaluation."""

    status: StatusStartBatchEvaluationResponseOrStr
    """The status of the batch evaluation."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the batch evaluation was created."""

    output_config: Optional[BedrockAgentcoreOutputConfig] = Field(default=UNSET, alias="outputConfig")
    """Exactly one member is set."""

    tags: Optional[dict[str, str]] = UNSET
    """The tags associated with the batch evaluation."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the KMS key used to encrypt evaluation data."""

    description: Optional[str] = UNSET
    """The description of the batch evaluation."""


class StartBatchEvaluationResponseDict(TypedDict):
    batch_evaluation_id: str
    batch_evaluation_arn: str
    batch_evaluation_name: str
    evaluators: NotRequired[list[EvaluatorDict]]
    insights: NotRequired[list[InsightDict]]
    status: StatusStartBatchEvaluationResponseOrStr
    created_at: str
    output_config: NotRequired[BedrockAgentcoreOutputConfigDict]
    tags: NotRequired[dict[str, str]]
    kms_key_arn: NotRequired[str]
    description: NotRequired[str]
