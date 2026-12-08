from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StickinessConfiguration(SdkBaseModel):
    identifier: str
    """The expression that identifies where to extract the session identifier from the request (for example,
    $context.header.x-session-id)."""

    timeout: Optional[int] = UNSET
    """The session stickiness timeout, in seconds. After this duration of inactivity, the session affinity expires.
    Valid values range from 1 to 86400."""

    composite_identifier: Optional[list[str]] = Field(default=UNSET, alias="compositeIdentifier")
    """Additional headers to include in session affinity routing. When set, requests are only considered part of the
    same session if both the identifier and all composite identifier values match."""


class StickinessConfigurationDict(TypedDict):
    identifier: str
    timeout: NotRequired[int]
    composite_identifier: NotRequired[list[str]]
