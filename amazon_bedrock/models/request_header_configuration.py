from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RequestHeaderConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    request_header_allowlist: Optional[list[str]] = Field(default=UNSET, alias="requestHeaderAllowlist")
    """A list of HTTP request headers that are allowed to be passed through to the runtime."""


class RequestHeaderConfigurationDict(TypedDict):
    request_header_allowlist: NotRequired[list[str]]
