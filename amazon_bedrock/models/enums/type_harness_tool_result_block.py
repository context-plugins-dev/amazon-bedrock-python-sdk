from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeHarnessToolResultBlock(str, Enum):
    """The type of tool use that produced this result."""

    TOOL_USE = "tool_use"
    SERVER_TOOL_USE = "server_tool_use"
    MCP_TOOL_USE = "mcp_tool_use"

    __str__ = str.__str__


TypeHarnessToolResultBlockOrStr: TypeAlias = Annotated[
    TypeHarnessToolResultBlock | str, open_enum_validator(TypeHarnessToolResultBlock)
]
