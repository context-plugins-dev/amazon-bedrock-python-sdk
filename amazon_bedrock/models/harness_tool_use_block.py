from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_tool_use import TypeToolUseOrStr


class HarnessToolUseBlock(SdkBaseModel):
    name: str
    """The name of the tool to call."""

    tool_use_id: str = Field(alias="toolUseId")
    """The unique ID of this tool use."""

    input: dict[str, Any]
    """The JSON input to pass to the tool."""

    type_: Optional[TypeToolUseOrStr] = Field(default=UNSET, alias="type")
    """The type of tool use."""

    server_name: Optional[str] = Field(default=UNSET, alias="serverName")
    """The name of the MCP server providing this tool."""


class HarnessToolUseBlockDict(TypedDict):
    name: str
    tool_use_id: str
    input: dict[str, Any]
    type_: NotRequired[TypeToolUseOrStr]
    server_name: NotRequired[str]
