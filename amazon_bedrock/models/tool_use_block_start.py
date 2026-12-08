from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_server_tool_use import TypeServerToolUseOrStr


class ToolUseBlockStart(SdkBaseModel):
    tool_use_id: str = Field(alias="toolUseId")
    """The ID for the tool request."""

    name: str
    """The name of the tool that the model is requesting to use."""

    type_: Optional[TypeServerToolUseOrStr] = Field(default=UNSET, alias="type")
    """The type for the tool request."""


class ToolUseBlockStartDict(TypedDict):
    tool_use_id: str
    name: str
    type_: NotRequired[TypeServerToolUseOrStr]
