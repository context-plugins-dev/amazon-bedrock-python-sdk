from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ProxyBypass(SdkBaseModel):
    domain_patterns: Optional[list[str]] = Field(default=UNSET, alias="domainPatterns")
    """Array of domain patterns that should bypass the proxy. Supports .amazonaws.com for subdomain matching or
    amazonaws.com for exact domain matching. Requests to these domains connect directly without using any proxy. Maximum
    253 characters per pattern."""


class ProxyBypassDict(TypedDict):
    domain_patterns: NotRequired[list[str]]
