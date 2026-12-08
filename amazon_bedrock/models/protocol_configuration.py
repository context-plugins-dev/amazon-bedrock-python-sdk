from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.server_protocol import ServerProtocolOrStr


class ProtocolConfiguration(SdkBaseModel):
    server_protocol: ServerProtocolOrStr = Field(alias="serverProtocol")
    """The server protocol for the agent runtime. This field specifies which protocol the agent runtime uses to
    communicate with clients."""

    port: Optional[int] = UNSET
    """The port on which the agent server listens. The port must be between 8000 and 12000, excluding the reserved port
    8443. When this field is omitted, the default is 8080 for HTTP and AGUI, 8000 for MCP, and 9000 for A2A."""

    path: Optional[str] = UNSET
    """The path on which the agent server accepts requests. The path must begin with /. When this field is omitted, the
    default is /invocations for HTTP and AGUI, /mcp for MCP, and / for A2A."""


class ProtocolConfigurationDict(TypedDict):
    server_protocol: ServerProtocolOrStr
    port: NotRequired[int]
    path: NotRequired[str]
