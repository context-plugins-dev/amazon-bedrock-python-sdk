from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .action_amazon_bedrock_rules_api import ActionAmazonBedrockRulesApi, ActionAmazonBedrockRulesApiDict
from .condition import Condition, ConditionDict


class GatewaysRulesRequestUpdateGatewayRule(SdkBaseModel):
    priority: Optional[int] = UNSET
    """The updated priority of the rule."""

    conditions: Optional[list[Condition]] = UNSET
    """The updated conditions for the rule."""

    actions: Optional[list[ActionAmazonBedrockRulesApi]] = UNSET
    """The updated actions for the rule."""

    description: Optional[str] = UNSET
    """The updated description of the rule."""


class GatewaysRulesRequestUpdateGatewayRuleDict(TypedDict):
    priority: NotRequired[int]
    conditions: NotRequired[list[ConditionDict]]
    actions: NotRequired[list[ActionAmazonBedrockRulesApiDict]]
    description: NotRequired[str]
