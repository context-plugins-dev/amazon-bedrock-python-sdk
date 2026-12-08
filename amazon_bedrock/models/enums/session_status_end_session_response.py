from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SessionStatusEndSessionResponse(str, Enum):
    """The current status of the session you ended."""

    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
    ENDED = "ENDED"

    __str__ = str.__str__


SessionStatusEndSessionResponseOrStr: TypeAlias = Annotated[
    SessionStatusEndSessionResponse | str, open_enum_validator(SessionStatusEndSessionResponse)
]
