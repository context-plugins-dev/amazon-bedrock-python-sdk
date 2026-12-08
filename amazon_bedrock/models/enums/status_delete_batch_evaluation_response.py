from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteBatchEvaluationResponse(str, Enum):
    """The status of the batch evaluation deletion operation."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_ERRORS = "COMPLETED_WITH_ERRORS"
    FAILED = "FAILED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusDeleteBatchEvaluationResponseOrStr: TypeAlias = Annotated[
    StatusDeleteBatchEvaluationResponse | str, open_enum_validator(StatusDeleteBatchEvaluationResponse)
]
