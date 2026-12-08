from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_amazon_bedrock_rules_api import ActionAmazonBedrockRulesApi, ActionAmazonBedrockRulesApiDict
from .condition import Condition, ConditionDict


class GatewaysRulesRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""

    priority: int
    """The priority of the rule. Rules are evaluated in order of priority, with lower numbers evaluated first. Must be
    between 1 and 1,000,000."""

    conditions: Optional[list[Condition]] = UNSET
    """The conditions that must be met for the rule to apply. Conditions can match on principals (IAM ARNs) or request
    paths."""

    actions: list[ActionAmazonBedrockRulesApi]
    """The actions to take when the rule conditions are met. Actions can route to a specific target or apply a
    configuration bundle override."""

    description: Optional[str] = UNSET
    """The description of the gateway rule."""


class GatewaysRulesRequestDict(TypedDict):
    client_token: NotRequired[str]
    priority: int
    conditions: NotRequired[list[ConditionDict]]
    actions: list[ActionAmazonBedrockRulesApiDict]
    description: NotRequired[str]
