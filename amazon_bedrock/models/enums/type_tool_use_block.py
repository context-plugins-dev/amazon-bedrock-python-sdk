from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeToolUseBlock(str, Enum):
    """The type for the tool request."""

    SERVER_TOOL_USE = "server_tool_use"

    __str__ = str.__str__


TypeToolUseBlockOrStr: TypeAlias = Annotated[TypeToolUseBlock | str, open_enum_validator(TypeToolUseBlock)]
