from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Period(str, Enum):
    """The time period for the rate limit. Valid values: second—Measures the rate limit over a one-second window.
    minute—Measures the rate limit over a one-minute window."""

    SECOND = "second"
    MINUTE = "minute"

    __str__ = str.__str__


PeriodOrStr: TypeAlias = Annotated[Period | str, open_enum_validator(Period)]
