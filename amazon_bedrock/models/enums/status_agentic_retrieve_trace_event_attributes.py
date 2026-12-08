from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAgenticRetrieveTraceEventAttributes(str, Enum):
    """The status of the current step."""

    IN_PROGRESS = "IN_PROGRESS"
    SUCCEEDED = "SUCCEEDED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAgenticRetrieveTraceEventAttributesOrStr: TypeAlias = Annotated[
    StatusAgenticRetrieveTraceEventAttributes | str, open_enum_validator(StatusAgenticRetrieveTraceEventAttributes)
]
