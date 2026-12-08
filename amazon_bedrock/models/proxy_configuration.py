from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy import Proxy, ProxyDict
from .proxy_bypass import ProxyBypass, ProxyBypassDict


class ProxyConfiguration(SdkBaseModel):
    proxies: list[Proxy]
    """An array of 1-5 proxy server configurations for domain-based routing. Each proxy can specify which domains it
    handles via domainPatterns, enabling flexible routing of different traffic through different proxies based on
    destination domain."""

    bypass: Optional[ProxyBypass] = UNSET


class ProxyConfigurationDict(TypedDict):
    proxies: list[ProxyDict]
    bypass: NotRequired[ProxyBypassDict]
