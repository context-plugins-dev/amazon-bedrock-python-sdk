from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Button(str, Enum):
    """The mouse button to use. Defaults to LEFT."""

    LEFT = "LEFT"
    RIGHT = "RIGHT"
    MIDDLE = "MIDDLE"

    __str__ = str.__str__


ButtonOrStr: TypeAlias = Annotated[Button | str, open_enum_validator(Button)]
