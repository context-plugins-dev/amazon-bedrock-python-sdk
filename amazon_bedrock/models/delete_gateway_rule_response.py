from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_gateway_rule_response import StatusDeleteGatewayRuleResponseOrStr


class DeleteGatewayRuleResponse(SdkBaseModel):
    rule_id: str = Field(alias="ruleId")
    """The unique identifier of the deleted rule."""

    status: StatusDeleteGatewayRuleResponseOrStr
    """The status of the rule deletion operation."""


class DeleteGatewayRuleResponseDict(TypedDict):
    rule_id: str
    status: StatusDeleteGatewayRuleResponseOrStr
