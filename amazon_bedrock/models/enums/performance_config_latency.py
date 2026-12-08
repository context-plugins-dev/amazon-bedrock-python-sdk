from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PerformanceConfigLatency(str, Enum):
    """Model performance settings for the request."""

    STANDARD = "standard"
    OPTIMIZED = "optimized"

    __str__ = str.__str__


PerformanceConfigLatencyOrStr: TypeAlias = Annotated[
    PerformanceConfigLatency | str, open_enum_validator(PerformanceConfigLatency)
]
