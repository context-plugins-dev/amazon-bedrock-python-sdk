from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetModelCustomizationJobResponse(str, Enum):
    """The status of the job. A successful job transitions from in-progress to completed when the output model is ready
    to use. If the job failed, the failure message contains information about why the job failed."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"
    STOPPING = "Stopping"
    STOPPED = "Stopped"

    __str__ = str.__str__


StatusGetModelCustomizationJobResponseOrStr: TypeAlias = Annotated[
    StatusGetModelCustomizationJobResponse | str, open_enum_validator(StatusGetModelCustomizationJobResponse)
]
