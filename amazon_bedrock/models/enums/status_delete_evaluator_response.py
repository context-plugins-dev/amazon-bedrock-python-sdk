from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteEvaluatorResponse(str, Enum):
    """The status of the evaluator deletion operation."""

    ACTIVE = "ACTIVE"
    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusDeleteEvaluatorResponseOrStr: TypeAlias = Annotated[
    StatusDeleteEvaluatorResponse | str, open_enum_validator(StatusDeleteEvaluatorResponse)
]
