from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCodeFlowFailureEvent(str, Enum):
    """The error code that identifies the type of failure that occurred."""

    VALIDATION = "VALIDATION"
    INTERNAL_SERVER = "INTERNAL_SERVER"
    NODE_EXECUTION_FAILED = "NODE_EXECUTION_FAILED"

    __str__ = str.__str__


ErrorCodeFlowFailureEventOrStr: TypeAlias = Annotated[
    ErrorCodeFlowFailureEvent | str, open_enum_validator(ErrorCodeFlowFailureEvent)
]
