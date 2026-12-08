from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_rule_detail import GatewayRuleDetail, GatewayRuleDetailDict


class ListGatewayRulesResponse(SdkBaseModel):
    gateway_rules: list[GatewayRuleDetail] = Field(alias="gatewayRules")
    """The list of gateway rules."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The pagination token to use in a subsequent request."""


class ListGatewayRulesResponseDict(TypedDict):
    gateway_rules: list[GatewayRuleDetailDict]
    next_token: NotRequired[str]
