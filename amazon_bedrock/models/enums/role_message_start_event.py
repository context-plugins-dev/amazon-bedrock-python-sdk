from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RoleMessageStartEvent(str, Enum):
    """The role for the message."""

    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"

    __str__ = str.__str__


RoleMessageStartEventOrStr: TypeAlias = Annotated[
    RoleMessageStartEvent | str, open_enum_validator(RoleMessageStartEvent)
]
