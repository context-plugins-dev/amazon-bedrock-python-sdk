from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDataProcessingDetails(str, Enum):
    """The status of the data processing sub-task of the job."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    STOPPING = "Stopping"
    STOPPED = "Stopped"
    FAILED = "Failed"
    NOT_STARTED = "NotStarted"

    __str__ = str.__str__


StatusDataProcessingDetailsOrStr: TypeAlias = Annotated[
    StatusDataProcessingDetails | str, open_enum_validator(StatusDataProcessingDetails)
]
