from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmznBedrockPerformanceConfigLatency(str, Enum):
    STANDARD = "standard"
    OPTIMIZED = "optimized"

    __str__ = str.__str__


XAmznBedrockPerformanceConfigLatencyOrStr: TypeAlias = Annotated[
    XAmznBedrockPerformanceConfigLatency | str, open_enum_validator(XAmznBedrockPerformanceConfigLatency)
]
