from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteBrowserResponse(str, Enum):
    """The current status of the browser deletion."""

    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"
    READY = "READY"
    DELETING = "DELETING"
    DELETE_FAILED = "DELETE_FAILED"
    DELETED = "DELETED"

    __str__ = str.__str__


StatusDeleteBrowserResponseOrStr: TypeAlias = Annotated[
    StatusDeleteBrowserResponse | str, open_enum_validator(StatusDeleteBrowserResponse)
]
