from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LatencyAmazonBedrockFlowsApi(str, Enum):
    """The latency optimization setting."""

    STANDARD = "standard"
    OPTIMIZED = "optimized"

    __str__ = str.__str__


LatencyAmazonBedrockFlowsApiOrStr: TypeAlias = Annotated[
    LatencyAmazonBedrockFlowsApi | str, open_enum_validator(LatencyAmazonBedrockFlowsApi)
]
