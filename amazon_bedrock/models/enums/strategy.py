from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Strategy(str, Enum):
    """The truncation strategy to use."""

    SLIDING_WINDOW = "sliding_window"
    SUMMARIZATION = "summarization"
    NONE = "none"

    __str__ = str.__str__


StrategyOrStr: TypeAlias = Annotated[Strategy | str, open_enum_validator(Strategy)]
