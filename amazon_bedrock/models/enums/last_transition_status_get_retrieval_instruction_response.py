from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastTransitionStatusGetRetrievalInstructionResponse(str, Enum):
    """The outcome or in-progress state of the most recent create or update. CREATING or UPDATING means the operation is
    still running. Independent of status. Always has a value from the create 202 onward. On a numbered version this is
    always CREATE_SUCCESSFUL: a version is created once, from reviewed content, and is immutable."""

    CREATING = "CREATING"
    UPDATING = "UPDATING"
    CREATE_SUCCESSFUL = "CREATE_SUCCESSFUL"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_SUCCESSFUL = "UPDATE_SUCCESSFUL"
    UPDATE_FAILED = "UPDATE_FAILED"

    __str__ = str.__str__


LastTransitionStatusGetRetrievalInstructionResponseOrStr: TypeAlias = Annotated[
    LastTransitionStatusGetRetrievalInstructionResponse | str,
    open_enum_validator(LastTransitionStatusGetRetrievalInstructionResponse),
]
