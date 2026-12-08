from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FilterStrength(str, Enum):
    """The filter strength setting for the guardrail content filter."""

    NONE = "NONE"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


FilterStrengthOrStr: TypeAlias = Annotated[FilterStrength | str, open_enum_validator(FilterStrength)]
