from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskStatus(str, Enum):
    """The status of the task that produced the result."""

    SUBMITTED = "submitted"
    WORKING = "working"
    COMPLETED = "completed"
    CANCELED = "canceled"
    FAILED = "failed"

    __str__ = str.__str__


TaskStatusOrStr: TypeAlias = Annotated[TaskStatus | str, open_enum_validator(TaskStatus)]
