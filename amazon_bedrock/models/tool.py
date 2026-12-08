from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cache_point_block import CachePointBlock, CachePointBlockDict
from .system_tool import SystemTool, SystemToolDict
from .tool_specification import ToolSpecification, ToolSpecificationDict


class Tool(SdkBaseModel):
    """Exactly one member is set."""

    tool_spec: Optional[ToolSpecification] = Field(default=UNSET, alias="toolSpec")
    system_tool: Optional[SystemTool] = Field(default=UNSET, alias="systemTool")
    cache_point: Optional[CachePointBlock] = Field(default=UNSET, alias="cachePoint")


class ToolDict(TypedDict):
    tool_spec: NotRequired[ToolSpecificationDict]
    system_tool: NotRequired[SystemToolDict]
    cache_point: NotRequired[CachePointBlockDict]
