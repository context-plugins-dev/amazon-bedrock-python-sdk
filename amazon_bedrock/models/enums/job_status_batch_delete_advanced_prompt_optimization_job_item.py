from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusBatchDeleteAdvancedPromptOptimizationJobItem(str, Enum):
    """The status of the deleted job."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"
    PARTIALLY_COMPLETED = "PartiallyCompleted"
    STOPPING = "Stopping"
    STOPPED = "Stopped"
    DELETING = "Deleting"

    __str__ = str.__str__


JobStatusBatchDeleteAdvancedPromptOptimizationJobItemOrStr: TypeAlias = Annotated[
    JobStatusBatchDeleteAdvancedPromptOptimizationJobItem | str,
    open_enum_validator(JobStatusBatchDeleteAdvancedPromptOptimizationJobItem),
]
