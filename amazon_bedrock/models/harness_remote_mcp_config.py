from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .harness_remote_mcp_outbound_auth import HarnessRemoteMcpOutboundAuth, HarnessRemoteMcpOutboundAuthDict


class HarnessRemoteMcpConfig(SdkBaseModel):
    url: str
    """URL of the MCP endpoint."""

    headers: Optional[dict[str, str]] = UNSET
    """Custom headers to include when connecting to the remote MCP server."""

    outbound_auth: Optional[HarnessRemoteMcpOutboundAuth] = Field(default=UNSET, alias="outboundAuth")
    """Exactly one member is set."""


class HarnessRemoteMcpConfigDict(TypedDict):
    url: str
    headers: NotRequired[dict[str, str]]
    outbound_auth: NotRequired[HarnessRemoteMcpOutboundAuthDict]
