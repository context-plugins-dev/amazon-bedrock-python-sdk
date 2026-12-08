from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusBrowsersSessionsListRequest(str, Enum):
    """The status of the browser sessions to list. Valid values include ACTIVE, STOPPING, and STOPPED. If not specified,
    sessions with any status are returned."""

    READY = "READY"
    TERMINATED = "TERMINATED"

    __str__ = str.__str__


StatusBrowsersSessionsListRequestOrStr: TypeAlias = Annotated[
    StatusBrowsersSessionsListRequest | str, open_enum_validator(StatusBrowsersSessionsListRequest)
]
