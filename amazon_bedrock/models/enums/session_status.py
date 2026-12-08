from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SessionStatus(str, Enum):
    """Status indicating whether the user's authorization session is in progress or has failed. This helps determine the
    next steps in the OAuth2 authentication flow."""

    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"

    __str__ = str.__str__


SessionStatusOrStr: TypeAlias = Annotated[SessionStatus | str, open_enum_validator(SessionStatus)]
