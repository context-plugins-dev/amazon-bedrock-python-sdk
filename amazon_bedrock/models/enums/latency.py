from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Latency(str, Enum):
    """To use a latency-optimized version of the model, set to optimized."""

    STANDARD = "standard"
    OPTIMIZED = "optimized"

    __str__ = str.__str__


LatencyOrStr: TypeAlias = Annotated[Latency | str, open_enum_validator(Latency)]
