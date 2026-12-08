from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_gateway_outbound_auth import HarnessGatewayOutboundAuth, HarnessGatewayOutboundAuthDict


class HarnessAgentCoreGatewayConfig(SdkBaseModel):
    gateway_arn: str = Field(alias="gatewayArn")
    """The ARN of the desired AgentCore Gateway."""

    outbound_auth: Optional[HarnessGatewayOutboundAuth] = Field(default=UNSET, alias="outboundAuth")
    """Exactly one member is set."""


class HarnessAgentCoreGatewayConfigDict(TypedDict):
    gateway_arn: str
    outbound_auth: NotRequired[HarnessGatewayOutboundAuthDict]
