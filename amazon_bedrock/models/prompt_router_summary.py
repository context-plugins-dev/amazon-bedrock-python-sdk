from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.type_prompt_router_summary import TypePromptRouterSummaryOrStr
from .prompt_router_target_model import PromptRouterTargetModel, PromptRouterTargetModelDict
from .routing_criteria import RoutingCriteria, RoutingCriteriaDict


class PromptRouterSummary(SdkBaseModel):
    prompt_router_name: str = Field(alias="promptRouterName")
    """The router's name."""

    routing_criteria: RoutingCriteria = Field(alias="routingCriteria")
    description: Optional[str] = UNSET
    """The router's description."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """When the router was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """When the router was updated."""

    prompt_router_arn: str = Field(alias="promptRouterArn")
    """The router's ARN."""

    models: list[PromptRouterTargetModel]
    """The router's models."""

    fallback_model: PromptRouterTargetModel = Field(alias="fallbackModel")
    status: Literal["AVAILABLE"] = "AVAILABLE"
    """The router's status."""

    type_: TypePromptRouterSummaryOrStr = Field(alias="type")
    """The summary's type."""


class PromptRouterSummaryDict(TypedDict):
    prompt_router_name: str
    routing_criteria: RoutingCriteriaDict
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    prompt_router_arn: str
    models: list[PromptRouterTargetModelDict]
    fallback_model: PromptRouterTargetModelDict
    status: Literal["AVAILABLE"]
    type_: TypePromptRouterSummaryOrStr
