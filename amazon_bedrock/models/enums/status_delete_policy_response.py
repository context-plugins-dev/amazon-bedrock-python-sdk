from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeletePolicyResponse(str, Enum):
    """The status of the policy deletion operation. This provides information about any issues that occurred during the
    deletion process."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    UPDATING = "UPDATING"
    DELETING = "DELETING"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusDeletePolicyResponseOrStr: TypeAlias = Annotated[
    StatusDeletePolicyResponse | str, open_enum_validator(StatusDeletePolicyResponse)
]
