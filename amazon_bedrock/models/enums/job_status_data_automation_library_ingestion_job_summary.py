from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobStatusDataAutomationLibraryIngestionJobSummary(str, Enum):
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    COMPLETED_WITH_ERRORS = "COMPLETED_WITH_ERRORS"
    FAILED = "FAILED"

    __str__ = str.__str__


JobStatusDataAutomationLibraryIngestionJobSummaryOrStr: TypeAlias = Annotated[
    JobStatusDataAutomationLibraryIngestionJobSummary | str,
    open_enum_validator(JobStatusDataAutomationLibraryIngestionJobSummary),
]
