from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ToolResultBlockDelta(SdkBaseModel):
    """Exactly one member is set."""

    text: Optional[str] = UNSET
    """The reasoning the model used to return the output."""

    json_value: Optional[dict[str, Any]] = Field(default=UNSET, alias="json")
    """The JSON schema for the tool result content block. see JSON Schema Reference."""


class ToolResultBlockDeltaDict(TypedDict):
    text: NotRequired[str]
    json_value: NotRequired[dict[str, Any]]
