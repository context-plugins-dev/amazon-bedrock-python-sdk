from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteCodeInterpreterResponse(str, Enum):
    """The current status of the code interpreter deletion."""

    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    READY = "READY"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusDeleteCodeInterpreterResponseOrStr: TypeAlias = Annotated[
    StatusDeleteCodeInterpreterResponse | str, open_enum_validator(StatusDeleteCodeInterpreterResponse)
]
