from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorCode(str, Enum):
    """The error code that identifies the type of failure that occurred at the node."""

    VALIDATION = "VALIDATION"
    DEPENDENCY_FAILED = "DEPENDENCY_FAILED"
    BAD_GATEWAY = "BAD_GATEWAY"
    INTERNAL_SERVER = "INTERNAL_SERVER"

    __str__ = str.__str__


ErrorCodeOrStr: TypeAlias = Annotated[ErrorCode | str, open_enum_validator(ErrorCode)]
