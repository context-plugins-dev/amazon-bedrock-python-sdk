from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAutomatedReasoningPolicyBuildLogEntry(str, Enum):
    """The status of the build step (e.g., SUCCESS, FAILED, IN_PROGRESS)."""

    APPLIED = "APPLIED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAutomatedReasoningPolicyBuildLogEntryOrStr: TypeAlias = Annotated[
    StatusAutomatedReasoningPolicyBuildLogEntry | str, open_enum_validator(StatusAutomatedReasoningPolicyBuildLogEntry)
]
