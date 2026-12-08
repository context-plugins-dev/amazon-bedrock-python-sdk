from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastTransitionStatusRetrievalInstructionSummary(str, Enum):
    """The outcome or in-progress state of the most recent create or update of the retrieval instruction."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    CREATE_SUCCESSFUL = "CREATE_SUCCESSFUL"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_SUCCESSFUL = "UPDATE_SUCCESSFUL"
    UPDATE_FAILED = "UPDATE_FAILED"

    __str__ = str.__str__


LastTransitionStatusRetrievalInstructionSummaryOrStr: TypeAlias = Annotated[
    LastTransitionStatusRetrievalInstructionSummary | str,
    open_enum_validator(LastTransitionStatusRetrievalInstructionSummary),
]
