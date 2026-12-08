from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DomainOverride(SdkBaseModel):
    default_domain: str = Field(alias="defaultDomain")
    """The default public domain name for the gateway. The gateway advertises this domain when a request doesn't select
    a specific domain."""

    alternate_domains: Optional[list[str]] = Field(default=UNSET, alias="alternateDomains")
    """Additional public domain names for the gateway, up to 10. Don't repeat the default domain or list a domain more
    than once. A request can select one of these domains, or the default domain, with the
    x-amzn-bedrock-agentcore-gateway-domain header. The gateway rejects a request that selects a domain that isn't
    configured."""


class DomainOverrideDict(TypedDict):
    default_domain: str
    alternate_domains: NotRequired[list[str]]
