from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastTransitionStatus(str, Enum):
    """Always CREATING on this response. Poll GetRetrievalInstruction until this member is neither CREATING nor
    UPDATING, then read the outcome from it."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    CREATE_SUCCESSFUL = "CREATE_SUCCESSFUL"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_SUCCESSFUL = "UPDATE_SUCCESSFUL"
    UPDATE_FAILED = "UPDATE_FAILED"

    __str__ = str.__str__


LastTransitionStatusOrStr: TypeAlias = Annotated[LastTransitionStatus | str, open_enum_validator(LastTransitionStatus)]
