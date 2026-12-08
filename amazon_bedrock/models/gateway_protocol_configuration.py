from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mcp_gateway_configuration import McpGatewayConfiguration, McpGatewayConfigurationDict


class GatewayProtocolConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    mcp: Optional[McpGatewayConfiguration] = UNSET


class GatewayProtocolConfigurationDict(TypedDict):
    mcp: NotRequired[McpGatewayConfigurationDict]
