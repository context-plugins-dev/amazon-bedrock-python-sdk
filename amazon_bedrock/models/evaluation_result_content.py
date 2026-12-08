from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_token_usage import BedrockAgentcoreTokenUsage, BedrockAgentcoreTokenUsageDict
from .context import Context, ContextDict


class EvaluationResultContent(SdkBaseModel):
    evaluator_arn: str = Field(alias="evaluatorArn")
    """The Amazon Resource Name (ARN) of the evaluator used to generate this result. For custom evaluators, this is the
    full ARN; for built-in evaluators, this follows the pattern Builtin.{EvaluatorName}."""

    evaluator_id: str = Field(alias="evaluatorId")
    """The unique identifier of the evaluator that produced this result. This matches the evaluatorId provided in the
    evaluation request and can be used to identify which evaluator generated specific results."""

    evaluator_name: str = Field(alias="evaluatorName")
    """The human-readable name of the evaluator used for this evaluation. For built-in evaluators, this is the
    descriptive name (e.g., "Helpfulness", "Correctness"); for custom evaluators, this is the user-defined name."""

    evaluation_dimension_name: Optional[str] = Field(default=UNSET, alias="evaluationDimensionName")
    """The name of the dimension that this result scores. This field is set only on results produced by an evaluator
    that uses a multi-dimensional rating scale, where each dimension is scored independently. For evaluators with a
    single rating scale, this field is absent."""

    explanation: Optional[str] = UNSET
    """The detailed explanation provided by the evaluator describing the reasoning behind the assigned score. This
    qualitative feedback helps understand why specific ratings were given and provides actionable insights for
    improvement."""

    context: Context
    """Exactly one member is set."""

    value: Optional[float] = UNSET
    """The numerical score assigned by the evaluator according to its configured rating scale. For numerical scales,
    this is a decimal value within the defined range. This field is not allowed for categorical scales."""

    label: Optional[str] = UNSET
    """The categorical label assigned by the evaluator when using a categorical rating scale. This provides a
    human-readable description of the evaluation result (e.g., "Excellent", "Good", "Poor") corresponding to the
    numerical value. For numerical scales, this field is optional and provides a natural language explanation of what
    the value means (e.g., value 0.5 = "Somewhat Helpful")."""

    token_usage: Optional[BedrockAgentcoreTokenUsage] = Field(default=UNSET, alias="tokenUsage")
    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """The error message describing what went wrong if the evaluation failed. Provides detailed information about
    evaluation failures to help diagnose and resolve issues with evaluator configuration or input data."""

    error_code: Optional[str] = Field(default=UNSET, alias="errorCode")
    """The error code indicating the type of failure that occurred during evaluation. Used to programmatically identify
    and handle different categories of evaluation errors."""

    ignored_reference_input_fields: Optional[list[str]] = Field(default=UNSET, alias="ignoredReferenceInputFields")
    """The list of reference input field names that were provided but not used by the evaluator. Helps identify which
    ground truth data was not consumed during evaluation."""


class EvaluationResultContentDict(TypedDict):
    evaluator_arn: str
    evaluator_id: str
    evaluator_name: str
    evaluation_dimension_name: NotRequired[str]
    explanation: NotRequired[str]
    context: ContextDict
    value: NotRequired[float]
    label: NotRequired[str]
    token_usage: NotRequired[BedrockAgentcoreTokenUsageDict]
    error_message: NotRequired[str]
    error_code: NotRequired[str]
    ignored_reference_input_fields: NotRequired[list[str]]
