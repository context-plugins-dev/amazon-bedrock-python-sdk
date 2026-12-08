from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ab_test_evaluation_config import AbTestEvaluationConfig, AbTestEvaluationConfigDict
from .gateway_filter import GatewayFilter, GatewayFilterDict
from .variant import Variant, VariantDict


class AbTestsRequest(SdkBaseModel):
    name: str
    """The name of the A/B test. Must be unique within your account."""

    description: Optional[str] = UNSET
    """The description of the A/B test."""

    gateway_arn: str = Field(alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway to use for traffic splitting."""

    variants: list[Variant]
    """The list of variants for the A/B test. Must contain exactly two variants: a control (C) and a treatment (T1),
    each with a configuration bundle or target reference and a traffic weight."""

    gateway_filter: Optional[GatewayFilter] = Field(default=UNSET, alias="gatewayFilter")
    evaluation_config: AbTestEvaluationConfig = Field(alias="evaluationConfig")
    """Exactly one member is set."""

    role_arn: str = Field(alias="roleArn")
    """The IAM role ARN that grants permissions for the A/B test to access gateway and evaluation resources."""

    enable_on_create: Optional[bool] = Field(default=UNSET, alias="enableOnCreate")
    """Whether to enable the A/B test immediately upon creation. If true, traffic splitting begins automatically."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If this token
    matches a previous request, the service ignores the request, but does not return an error."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to associate with the A/B test."""


class AbTestsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    gateway_arn: str
    variants: list[VariantDict]
    gateway_filter: NotRequired[GatewayFilterDict]
    evaluation_config: AbTestEvaluationConfigDict
    role_arn: str
    enable_on_create: NotRequired[bool]
    client_token: NotRequired[str]
    tags: NotRequired[dict[str, str]]
