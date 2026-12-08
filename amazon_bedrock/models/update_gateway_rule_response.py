from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .action_amazon_bedrock_rules_api import ActionAmazonBedrockRulesApi, ActionAmazonBedrockRulesApiDict
from .condition import Condition, ConditionDict
from .enums.status_amazon_bedrock_rules_api import StatusAmazonBedrockRulesApiOrStr
from .system_managed_block import SystemManagedBlock, SystemManagedBlockDict


class UpdateGatewayRuleResponse(SdkBaseModel):
    rule_id: str = Field(alias="ruleId")
    """The unique identifier of the gateway rule."""

    gateway_arn: str = Field(alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway that the rule belongs to."""

    priority: int
    """The priority of the rule. Rules are evaluated in order of priority, with lower numbers evaluated first."""

    conditions: Optional[list[Condition]] = UNSET
    """The conditions that must be met for the rule to apply."""

    actions: list[ActionAmazonBedrockRulesApi]
    """The actions to take when the rule conditions are met."""

    description: Optional[str] = UNSET
    """The description of the gateway rule."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the rule was created."""

    status: StatusAmazonBedrockRulesApiOrStr
    """The current status of the rule."""

    system: Optional[SystemManagedBlock] = UNSET
    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp when the rule was last updated."""


class UpdateGatewayRuleResponseDict(TypedDict):
    rule_id: str
    gateway_arn: str
    priority: int
    conditions: NotRequired[list[ConditionDict]]
    actions: list[ActionAmazonBedrockRulesApiDict]
    description: NotRequired[str]
    created_at: RFC3339DateTime
    status: StatusAmazonBedrockRulesApiOrStr
    system: NotRequired[SystemManagedBlockDict]
    updated_at: NotRequired[RFC3339DateTime]
