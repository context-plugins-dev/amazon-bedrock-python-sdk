from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TestRunStatus(str, Enum):
    """The overall status of the test run (e.g., COMPLETED, FAILED, IN_PROGRESS)."""

    NOT_STARTED = "NOT_STARTED"
    SCHEDULED = "SCHEDULED"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


TestRunStatusOrStr: TypeAlias = Annotated[TestRunStatus | str, open_enum_validator(TestRunStatus)]
