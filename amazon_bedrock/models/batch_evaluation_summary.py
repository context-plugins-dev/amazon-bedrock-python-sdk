from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_bedrock_evaluations_api import StatusAmazonBedrockEvaluationsApiOrStr
from .evaluation_job_results import EvaluationJobResults, EvaluationJobResultsDict
from .evaluator import Evaluator, EvaluatorDict
from .insight import Insight, InsightDict


class BatchEvaluationSummary(SdkBaseModel):
    batch_evaluation_id: str = Field(alias="batchEvaluationId")
    """The unique identifier of the batch evaluation."""

    batch_evaluation_arn: str = Field(alias="batchEvaluationArn")
    """The Amazon Resource Name (ARN) of the batch evaluation."""

    batch_evaluation_name: str = Field(alias="batchEvaluationName")
    """The name of the batch evaluation."""

    status: StatusAmazonBedrockEvaluationsApiOrStr
    """The current status of the batch evaluation."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the batch evaluation was created."""

    description: Optional[str] = UNSET
    """The description of the batch evaluation."""

    evaluators: Optional[list[Evaluator]] = UNSET
    """The list of evaluators applied during the batch evaluation."""

    insights: Optional[list[Insight]] = UNSET
    """The list of insight analyses applied during the batch evaluation."""

    evaluation_results: Optional[EvaluationJobResults] = Field(default=UNSET, alias="evaluationResults")
    error_details: Optional[list[str]] = Field(default=UNSET, alias="errorDetails")
    """The error details if the batch evaluation encountered failures."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the KMS key used to encrypt evaluation data."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the batch evaluation was last updated."""


class BatchEvaluationSummaryDict(TypedDict):
    batch_evaluation_id: str
    batch_evaluation_arn: str
    batch_evaluation_name: str
    status: StatusAmazonBedrockEvaluationsApiOrStr
    created_at: str
    description: NotRequired[str]
    evaluators: NotRequired[list[EvaluatorDict]]
    insights: NotRequired[list[InsightDict]]
    evaluation_results: NotRequired[EvaluationJobResultsDict]
    error_details: NotRequired[list[str]]
    kms_key_arn: NotRequired[str]
    updated_at: NotRequired[str]
