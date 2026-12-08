from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusValidationDetails(str, Enum):
    """The status of the validation sub-task of the job."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    STOPPING = "Stopping"
    STOPPED = "Stopped"
    FAILED = "Failed"
    NOT_STARTED = "NotStarted"

    __str__ = str.__str__


StatusValidationDetailsOrStr: TypeAlias = Annotated[
    StatusValidationDetails | str, open_enum_validator(StatusValidationDetails)
]
