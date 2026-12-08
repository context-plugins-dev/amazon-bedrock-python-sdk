from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusUpdatePolicyEngineResponse(str, Enum):
    """The current status of the updated policy engine."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusUpdatePolicyEngineResponseOrStr: TypeAlias = Annotated[
    StatusUpdatePolicyEngineResponse | str, open_enum_validator(StatusUpdatePolicyEngineResponse)
]
