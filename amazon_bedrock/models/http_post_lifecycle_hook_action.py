from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HttpPostLifecycleHookAction(SdkBaseModel):
    path: str
    """The path in the agent's container that AgentCore Runtime sends the POST request to."""

    port: Optional[int] = UNSET
    """The port in the agent's container that AgentCore Runtime sends the POST request to. If you don't specify a port,
    the default is the runtime's server port: the port in the protocol configuration if one is set, otherwise the
    protocol's default port."""


class HttpPostLifecycleHookActionDict(TypedDict):
    path: str
    port: NotRequired[int]
