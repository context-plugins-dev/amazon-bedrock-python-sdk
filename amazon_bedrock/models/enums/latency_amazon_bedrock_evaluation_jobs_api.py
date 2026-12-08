from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LatencyAmazonBedrockEvaluationJobsApi(str, Enum):
    """Specifies whether to use the latency-optimized or standard version of a model or inference profile."""

    STANDARD = "standard"
    OPTIMIZED = "optimized"

    __str__ = str.__str__


LatencyAmazonBedrockEvaluationJobsApiOrStr: TypeAlias = Annotated[
    LatencyAmazonBedrockEvaluationJobsApi | str, open_enum_validator(LatencyAmazonBedrockEvaluationJobsApi)
]
