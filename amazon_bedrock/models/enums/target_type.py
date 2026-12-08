from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetType(str, Enum):
    """The type of location that targetId refers to."""

    SPAN_ID = "SPAN_ID"
    TRACE_ID = "TRACE_ID"
    SPAN_NAME = "SPAN_NAME"

    __str__ = str.__str__


TargetTypeOrStr: TypeAlias = Annotated[TargetType | str, open_enum_validator(TargetType)]
