from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusModelCustomizationJobSummary(str, Enum):
    """Status of the customization job."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"
    STOPPING = "Stopping"
    STOPPED = "Stopped"

    __str__ = str.__str__


StatusModelCustomizationJobSummaryOrStr: TypeAlias = Annotated[
    StatusModelCustomizationJobSummary | str, open_enum_validator(StatusModelCustomizationJobSummary)
]
