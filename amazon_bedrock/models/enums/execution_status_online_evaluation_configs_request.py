from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExecutionStatusOnlineEvaluationConfigsRequest(str, Enum):
    """The updated execution status to enable or disable the online evaluation."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


ExecutionStatusOnlineEvaluationConfigsRequestOrStr: TypeAlias = Annotated[
    ExecutionStatusOnlineEvaluationConfigsRequest | str,
    open_enum_validator(ExecutionStatusOnlineEvaluationConfigsRequest),
]
