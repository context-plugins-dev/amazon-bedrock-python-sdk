from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SynchronizationType(str, Enum):
    """The type of synchronization used for this record."""

    URL = "URL"

    __str__ = str.__str__


SynchronizationTypeOrStr: TypeAlias = Annotated[SynchronizationType | str, open_enum_validator(SynchronizationType)]
