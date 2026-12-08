from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusTrainingDetails(str, Enum):
    """The status of the training sub-task of the job."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    STOPPING = "Stopping"
    STOPPED = "Stopped"
    FAILED = "Failed"
    NOT_STARTED = "NotStarted"

    __str__ = str.__str__


StatusTrainingDetailsOrStr: TypeAlias = Annotated[
    StatusTrainingDetails | str, open_enum_validator(StatusTrainingDetails)
]
