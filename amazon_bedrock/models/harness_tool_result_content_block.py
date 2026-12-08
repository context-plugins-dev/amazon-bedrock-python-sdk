from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HarnessToolResultContentBlock(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """Text content."""

    json_value: Optional[dict[str, Any]] = Field(default=UNSET, alias="json")
    """JSON content."""


class HarnessToolResultContentBlockDict(TypedDict):
    text: NotRequired[str]
    json_value: NotRequired[dict[str, Any]]
