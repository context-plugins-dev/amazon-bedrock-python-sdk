from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusGetAdvancedPromptOptimizationJobResponse(str, Enum):
    """The status of the advanced prompt optimization job."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"
    PARTIALLY_COMPLETED = "PartiallyCompleted"
    STOPPING = "Stopping"
    STOPPED = "Stopped"
    DELETING = "Deleting"

    __str__ = str.__str__


JobStatusGetAdvancedPromptOptimizationJobResponseOrStr: TypeAlias = Annotated[
    JobStatusGetAdvancedPromptOptimizationJobResponse | str,
    open_enum_validator(JobStatusGetAdvancedPromptOptimizationJobResponse),
]
