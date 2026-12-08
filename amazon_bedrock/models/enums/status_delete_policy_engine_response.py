from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeletePolicyEngineResponse(str, Enum):
    """The status of the policy engine deletion operation. This provides status about any issues that occurred during
    the deletion process."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusDeletePolicyEngineResponseOrStr: TypeAlias = Annotated[
    StatusDeletePolicyEngineResponse | str, open_enum_validator(StatusDeletePolicyEngineResponse)
]
