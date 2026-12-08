from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SessionStatusUpdateSessionResponse(str, Enum):
    """The status of the session you updated."""

    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
    ENDED = "ENDED"

    __str__ = str.__str__


SessionStatusUpdateSessionResponseOrStr: TypeAlias = Annotated[
    SessionStatusUpdateSessionResponse | str, open_enum_validator(SessionStatusUpdateSessionResponse)
]
