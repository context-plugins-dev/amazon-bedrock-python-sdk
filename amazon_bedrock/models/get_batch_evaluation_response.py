from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_output_config import BedrockAgentcoreOutputConfig, BedrockAgentcoreOutputConfigDict
from .data_source_config import DataSourceConfig, DataSourceConfigDict
from .enums.status_amazon_bedrock_evaluations_api import StatusAmazonBedrockEvaluationsApiOrStr
from .evaluation_job_results import EvaluationJobResults, EvaluationJobResultsDict
from .evaluator import Evaluator, EvaluatorDict
from .execution_summary_clustering_result_content import (
    ExecutionSummaryClusteringResultContent,
    ExecutionSummaryClusteringResultContentDict,
)
from .failure_analysis_result_content import FailureAnalysisResultContent, FailureAnalysisResultContentDict
from .insight import Insight, InsightDict
from .insight_result import InsightResult, InsightResultDict
from .user_intent_clustering_result_content import (
    UserIntentClusteringResultContent,
    UserIntentClusteringResultContentDict,
)


class GetBatchEvaluationResponse(SdkBaseModel):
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

    evaluators: Optional[list[Evaluator]] = UNSET
    """The list of evaluators applied during the batch evaluation."""

    insights: Optional[list[Insight]] = UNSET
    """The list of insight analyses applied during the batch evaluation."""

    data_source_config: Optional[DataSourceConfig] = Field(default=UNSET, alias="dataSourceConfig")
    """Exactly one member is set."""

    output_config: Optional[BedrockAgentcoreOutputConfig] = Field(default=UNSET, alias="outputConfig")
    """Exactly one member is set."""

    evaluation_results: Optional[EvaluationJobResults] = Field(default=UNSET, alias="evaluationResults")
    insight_results: Optional[list[InsightResult]] = Field(default=UNSET, alias="insightResults")
    """The insights generated when the batch evaluation includes the Builtin.FailureAnalysis evaluator. Each insight
    groups related failures found across the evaluated sessions. An empty list means that no failures were found. If the
    analysis fails, this field is omitted and errorDetails describes the error."""

    failure_analysis_result: Optional[FailureAnalysisResultContent] = Field(
        default=UNSET, alias="failureAnalysisResult"
    )
    user_intent_result: Optional[UserIntentClusteringResultContent] = Field(default=UNSET, alias="userIntentResult")
    execution_summary_result: Optional[ExecutionSummaryClusteringResultContent] = Field(
        default=UNSET, alias="executionSummaryResult"
    )
    error_details: Optional[list[str]] = Field(default=UNSET, alias="errorDetails")
    """The error details if the batch evaluation encountered failures."""

    description: Optional[str] = UNSET
    """The description of the batch evaluation."""

    updated_at: Optional[str] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the batch evaluation was last updated."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="kmsKeyArn")
    """The ARN of the KMS key used to encrypt evaluation data."""


class GetBatchEvaluationResponseDict(TypedDict):
    batch_evaluation_id: str
    batch_evaluation_arn: str
    batch_evaluation_name: str
    status: StatusAmazonBedrockEvaluationsApiOrStr
    created_at: str
    evaluators: NotRequired[list[EvaluatorDict]]
    insights: NotRequired[list[InsightDict]]
    data_source_config: NotRequired[DataSourceConfigDict]
    output_config: NotRequired[BedrockAgentcoreOutputConfigDict]
    evaluation_results: NotRequired[EvaluationJobResultsDict]
    insight_results: NotRequired[list[InsightResultDict]]
    failure_analysis_result: NotRequired[FailureAnalysisResultContentDict]
    user_intent_result: NotRequired[UserIntentClusteringResultContentDict]
    execution_summary_result: NotRequired[ExecutionSummaryClusteringResultContentDict]
    error_details: NotRequired[list[str]]
    description: NotRequired[str]
    updated_at: NotRequired[str]
    kms_key_arn: NotRequired[str]
