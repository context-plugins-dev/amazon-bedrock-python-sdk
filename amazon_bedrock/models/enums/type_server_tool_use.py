from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeServerToolUse(str, Enum):
    """The type for the tool request."""

    SERVER_TOOL_USE = "server_tool_use"

    __str__ = str.__str__


TypeServerToolUseOrStr: TypeAlias = Annotated[TypeServerToolUse | str, open_enum_validator(TypeServerToolUse)]
