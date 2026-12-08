from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteAbTestResponse(str, Enum):
    """The status of the A/B test deletion operation."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    CREATE_FAILED = "CREATE_FAILED"
    UPDATING = "UPDATING"
    UPDATE_FAILED = "UPDATE_FAILED"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusDeleteAbTestResponseOrStr: TypeAlias = Annotated[
    StatusDeleteAbTestResponse | str, open_enum_validator(StatusDeleteAbTestResponse)
]
