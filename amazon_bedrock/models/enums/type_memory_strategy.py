from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeMemoryStrategy(str, Enum):
    """The type of the memory strategy."""

    SEMANTIC = "SEMANTIC"
    SUMMARIZATION = "SUMMARIZATION"
    USER_PREFERENCE = "USER_PREFERENCE"
    CUSTOM = "CUSTOM"
    EPISODIC = "EPISODIC"

    __str__ = str.__str__


TypeMemoryStrategyOrStr: TypeAlias = Annotated[TypeMemoryStrategy | str, open_enum_validator(TypeMemoryStrategy)]
