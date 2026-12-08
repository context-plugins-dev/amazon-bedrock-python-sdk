from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomOutputStatus(str, Enum):
    """Status of blueprint match"""

    MATCH = "MATCH"
    NO_MATCH = "NO_MATCH"

    __str__ = str.__str__


CustomOutputStatusOrStr: TypeAlias = Annotated[CustomOutputStatus | str, open_enum_validator(CustomOutputStatus)]
