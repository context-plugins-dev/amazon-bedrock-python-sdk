from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCreateEvaluatorResponse(str, Enum):
    """The status of the evaluator creation operation."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusCreateEvaluatorResponseOrStr: TypeAlias = Annotated[
    StatusCreateEvaluatorResponse | str, open_enum_validator(StatusCreateEvaluatorResponse)
]
