from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_server_tool_use import TypeServerToolUseOrStr


class ToolUseBlock(SdkBaseModel):
    tool_use_id: str = Field(alias="toolUseId")
    """The ID for the tool request."""

    name: str
    """The name of the tool that the model wants to use."""

    input: dict[str, Any]
    """The input to pass to the tool."""

    type_: Optional[TypeServerToolUseOrStr] = Field(default=UNSET, alias="type")
    """The type for the tool request."""


class ToolUseBlockDict(TypedDict):
    tool_use_id: str
    name: str
    input: dict[str, Any]
    type_: NotRequired[TypeServerToolUseOrStr]
