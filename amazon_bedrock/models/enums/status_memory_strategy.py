from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMemoryStrategy(str, Enum):
    """The current status of the memory strategy."""

    CREATING = "CREATING"
    ACTIVE = "ACTIVE"
    DELETING = "DELETING"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusMemoryStrategyOrStr: TypeAlias = Annotated[StatusMemoryStrategy | str, open_enum_validator(StatusMemoryStrategy)]
