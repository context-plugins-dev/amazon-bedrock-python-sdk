from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ButtonMouseDragArguments(str, Enum):
    """The mouse button to use for the drag. Defaults to LEFT."""

    LEFT = "LEFT"
    RIGHT = "RIGHT"
    MIDDLE = "MIDDLE"

    __str__ = str.__str__


ButtonMouseDragArgumentsOrStr: TypeAlias = Annotated[
    ButtonMouseDragArguments | str, open_enum_validator(ButtonMouseDragArguments)
]
