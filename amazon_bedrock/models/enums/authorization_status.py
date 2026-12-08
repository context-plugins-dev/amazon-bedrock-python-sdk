from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AuthorizationStatus(str, Enum):
    """Authorization status."""

    AUTHORIZED = "AUTHORIZED"
    NOT_AUTHORIZED = "NOT_AUTHORIZED"

    __str__ = str.__str__


AuthorizationStatusOrStr: TypeAlias = Annotated[AuthorizationStatus | str, open_enum_validator(AuthorizationStatus)]
