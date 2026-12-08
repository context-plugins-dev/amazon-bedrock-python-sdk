from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Category(str, Enum):
    """The category of the input field."""

    LOOP_CONDITION = "LoopCondition"
    RETURN_VALUE_TO_LOOP_START = "ReturnValueToLoopStart"
    EXIT_LOOP = "ExitLoop"

    __str__ = str.__str__


CategoryOrStr: TypeAlias = Annotated[Category | str, open_enum_validator(Category)]
