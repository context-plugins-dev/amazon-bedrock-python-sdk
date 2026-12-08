from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ab_test_evaluation_config import AbTestEvaluationConfig, AbTestEvaluationConfigDict
from .ab_test_results import AbTestResults, AbTestResultsDict
from .enums.execution_status_variant_ghrmej import ExecutionStatusVariantGhrmejOrStr
from .enums.status import StatusOrStr
from .gateway_filter import GatewayFilter, GatewayFilterDict
from .variant import Variant, VariantDict


class GetAbTestResponse(SdkBaseModel):
    ab_test_id: str = Field(alias="abTestId")
    """The unique identifier of the A/B test."""

    ab_test_arn: str = Field(alias="abTestArn")
    """The Amazon Resource Name (ARN) of the A/B test."""

    name: str
    """The name of the A/B test."""

    description: Optional[str] = UNSET
    """The description of the A/B test."""

    status: StatusOrStr
    """The current status of the A/B test."""

    execution_status: ExecutionStatusVariantGhrmejOrStr = Field(alias="executionStatus")
    """The execution status indicating whether the A/B test is currently running."""

    gateway_arn: str = Field(alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway used for traffic splitting."""

    variants: list[Variant]
    """The list of variants in the A/B test."""

    gateway_filter: Optional[GatewayFilter] = Field(default=UNSET, alias="gatewayFilter")
    evaluation_config: AbTestEvaluationConfig = Field(alias="evaluationConfig")
    """Exactly one member is set."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The IAM role ARN used by the A/B test."""

    current_run_id: Optional[str] = Field(default=UNSET, alias="currentRunId")
    """The identifier of the current run of the A/B test."""

    error_details: Optional[list[str]] = Field(default=UNSET, alias="errorDetails")
    """The error details if the A/B test encountered failures."""

    started_at: Optional[str] = Field(default=UNSET, alias="startedAt")
    """The timestamp when the A/B test was started."""

    stopped_at: Optional[str] = Field(default=UNSET, alias="stoppedAt")
    """The timestamp when the A/B test was stopped."""

    max_duration_expires_at: Optional[str] = Field(default=UNSET, alias="maxDurationExpiresAt")
    """The timestamp when the A/B test will automatically expire."""

    created_at: str = Field(alias="createdAt")
    """The timestamp when the A/B test was created."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp when the A/B test was last updated."""

    results: Optional[AbTestResults] = UNSET


class GetAbTestResponseDict(TypedDict):
    ab_test_id: str
    ab_test_arn: str
    name: str
    description: NotRequired[str]
    status: StatusOrStr
    execution_status: ExecutionStatusVariantGhrmejOrStr
    gateway_arn: str
    variants: list[VariantDict]
    gateway_filter: NotRequired[GatewayFilterDict]
    evaluation_config: AbTestEvaluationConfigDict
    role_arn: NotRequired[str]
    current_run_id: NotRequired[str]
    error_details: NotRequired[list[str]]
    started_at: NotRequired[str]
    stopped_at: NotRequired[str]
    max_duration_expires_at: NotRequired[str]
    created_at: str
    updated_at: str
    results: NotRequired[AbTestResultsDict]
