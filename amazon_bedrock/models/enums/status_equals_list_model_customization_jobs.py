from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusEqualsListModelCustomizationJobs(str, Enum):
    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"
    STOPPING = "Stopping"
    STOPPED = "Stopped"

    __str__ = str.__str__


StatusEqualsListModelCustomizationJobsOrStr: TypeAlias = Annotated[
    StatusEqualsListModelCustomizationJobs | str, open_enum_validator(StatusEqualsListModelCustomizationJobs)
]
