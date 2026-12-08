from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeHarnessHookEvent(str, Enum):
    """The type of lifecycle hook event."""

    BEFORE_TOOL_CALL = "before_tool_call"
    AFTER_TOOL_CALL = "after_tool_call"
    BEFORE_INVOCATION = "before_invocation"
    AFTER_INVOCATION = "after_invocation"

    __str__ = str.__str__


TypeHarnessHookEventOrStr: TypeAlias = Annotated[TypeHarnessHookEvent | str, open_enum_validator(TypeHarnessHookEvent)]
