from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusModelImportJobSummary(str, Enum):
    """The status of the imported job."""

    IN_PROGRESS = "InProgress"
    COMPLETED = "Completed"
    FAILED = "Failed"

    __str__ = str.__str__


StatusModelImportJobSummaryOrStr: TypeAlias = Annotated[
    StatusModelImportJobSummary | str, open_enum_validator(StatusModelImportJobSummary)
]
