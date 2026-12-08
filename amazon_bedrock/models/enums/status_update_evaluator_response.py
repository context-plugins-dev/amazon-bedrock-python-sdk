from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdateEvaluatorResponse(str, Enum):
    """The status of the evaluator update operation."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusUpdateEvaluatorResponseOrStr: TypeAlias = Annotated[
    StatusUpdateEvaluatorResponse | str, open_enum_validator(StatusUpdateEvaluatorResponse)
]
