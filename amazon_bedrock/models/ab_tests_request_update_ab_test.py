from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ab_test_evaluation_config import AbTestEvaluationConfig, AbTestEvaluationConfigDict
from .enums.execution_status_ab_tests_request import ExecutionStatusAbTestsRequestOrStr
from .gateway_filter import GatewayFilter, GatewayFilterDict
from .variant import Variant, VariantDict


class AbTestsRequestUpdateAbTest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, the service ignores the request, but does not return an error."""

    name: Optional[str] = UNSET
    """The updated name of the A/B test."""

    description: Optional[str] = UNSET
    """The updated description of the A/B test."""

    variants: Optional[list[Variant]] = UNSET
    """The updated list of variants."""

    gateway_filter: Optional[GatewayFilter] = Field(default=UNSET, alias="gatewayFilter")
    evaluation_config: Optional[AbTestEvaluationConfig] = Field(default=UNSET, alias="evaluationConfig")
    """Exactly one member is set."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The updated IAM role ARN."""

    execution_status: Optional[ExecutionStatusAbTestsRequestOrStr] = Field(default=UNSET, alias="executionStatus")
    """The updated execution status to enable or disable the A/B test."""


class AbTestsRequestUpdateAbTestDict(TypedDict):
    client_token: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    variants: NotRequired[list[VariantDict]]
    gateway_filter: NotRequired[GatewayFilterDict]
    evaluation_config: NotRequired[AbTestEvaluationConfigDict]
    role_arn: NotRequired[str]
    execution_status: NotRequired[ExecutionStatusAbTestsRequestOrStr]
