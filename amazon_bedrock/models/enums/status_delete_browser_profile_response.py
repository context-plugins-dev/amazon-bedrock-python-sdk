from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeleteBrowserProfileResponse(str, Enum):
    """The current status of the browser profile deletion."""

    READY = "READY"
    DELETING = "DELETING"
    DELETED = "DELETED"
    SAVING = "SAVING"

    __str__ = str.__str__


StatusDeleteBrowserProfileResponseOrStr: TypeAlias = Annotated[
    StatusDeleteBrowserProfileResponse | str, open_enum_validator(StatusDeleteBrowserProfileResponse)
]
