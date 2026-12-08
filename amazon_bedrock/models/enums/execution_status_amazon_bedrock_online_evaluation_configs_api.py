from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionStatusAmazonBedrockOnlineEvaluationConfigsApi(str, Enum):
    """The execution status indicating whether the online evaluation is currently running."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ExecutionStatusAmazonBedrockOnlineEvaluationConfigsApiOrStr: TypeAlias = Annotated[
    ExecutionStatusAmazonBedrockOnlineEvaluationConfigsApi | str,
    open_enum_validator(ExecutionStatusAmazonBedrockOnlineEvaluationConfigsApi),
]
