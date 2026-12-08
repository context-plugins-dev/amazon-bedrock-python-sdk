from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .prompt_router_target_model import PromptRouterTargetModel, PromptRouterTargetModelDict
from .routing_criteria import RoutingCriteria, RoutingCriteriaDict
from .tag_model import TagModel, TagModelDict


class PromptRoutersRequest(SdkBaseModel):
    client_request_token: Optional[str] = Field(default=UNSET, alias="clientRequestToken")
    """A unique, case-sensitive identifier that you provide to ensure idempotency of your requests. If not specified,
    the Amazon Web Services SDK automatically generates one for you."""

    prompt_router_name: str = Field(alias="promptRouterName")
    """The name of the prompt router. The name must be unique within your Amazon Web Services account in the current
    region."""

    models: list[PromptRouterTargetModel]
    """A list of foundation models that the prompt router can route requests to. At least one model must be
    specified."""

    description: Optional[str] = UNSET
    """An optional description of the prompt router to help identify its purpose."""

    routing_criteria: RoutingCriteria = Field(alias="routingCriteria")
    fallback_model: PromptRouterTargetModel = Field(alias="fallbackModel")
    tags: Optional[list[TagModel]] = UNSET
    """An array of key-value pairs to apply to this resource as tags. You can use tags to categorize and manage your
    Amazon Web Services resources."""


class PromptRoutersRequestDict(TypedDict):
    client_request_token: NotRequired[str]
    prompt_router_name: str
    models: list[PromptRouterTargetModelDict]
    description: NotRequired[str]
    routing_criteria: RoutingCriteriaDict
    fallback_model: PromptRouterTargetModelDict
    tags: NotRequired[list[TagModelDict]]
