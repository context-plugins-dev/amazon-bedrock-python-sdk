from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .proxy_credentials import ProxyCredentials, ProxyCredentialsDict


class ExternalProxy(SdkBaseModel):
    server: str
    """The hostname of the proxy server. Must be a valid DNS hostname (maximum 253 characters)."""

    port: int
    """The port number of the proxy server. Valid range: 1-65535."""

    domain_patterns: Optional[list[str]] = Field(default=UNSET, alias="domainPatterns")
    """Optional array of domain patterns that should route through this specific proxy. Supports .example.com for
    subdomain matching (matches any subdomain of example.com) or example.com for exact domain matching. If omitted, this
    proxy acts as a catch-all for domains not matched by other proxies. Maximum 100 patterns per proxy, each up to 253
    characters."""

    credentials: Optional[ProxyCredentials] = UNSET
    """Exactly one member is set."""


class ExternalProxyDict(TypedDict):
    server: str
    port: int
    domain_patterns: NotRequired[list[str]]
    credentials: NotRequired[ProxyCredentialsDict]
