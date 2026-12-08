from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ToolReference(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of tool reference."""

    name: Optional[str] = UNSET
    """The name of the tool. Must match the name of a tool declared in the top-level tool configuration."""

    server_name: Optional[str] = Field(default=UNSET, alias="serverName")
    """The name of the MCP server that provides the tool. Required when referencing an MCP tool."""


class ToolReferenceDict(TypedDict):
    type_: NotRequired[str]
    name: NotRequired[str]
    server_name: NotRequired[str]
