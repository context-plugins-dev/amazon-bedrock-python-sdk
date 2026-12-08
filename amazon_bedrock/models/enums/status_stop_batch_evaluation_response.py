from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStopBatchEvaluationResponse(str, Enum):
    """The status of the batch evaluation after the stop request."""

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_ERRORS = "COMPLETED_WITH_ERRORS"
    FAILED = "FAILED"
    STOPPING = "STOPPING"
    STOPPED = "STOPPED"
    DELETING = "DELETING"

    __str__ = str.__str__


StatusStopBatchEvaluationResponseOrStr: TypeAlias = Annotated[
    StatusStopBatchEvaluationResponse | str, open_enum_validator(StatusStopBatchEvaluationResponse)
]
