from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessToolResultBlockDelta(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """A text tool result delta."""

    json_value: Optional[dict[str, Any]] = Field(default=UNSET, alias="json")
    """A JSON tool result delta."""


class HarnessToolResultBlockDeltaDict(TypedDict):
    text: NotRequired[str]
    json_value: NotRequired[dict[str, Any]]
