from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class System(str, Enum):
    """Selective guarding mode for system prompts."
    """

    SELECTIVE = "SELECTIVE"
    COMPREHENSIVE = "COMPREHENSIVE"

    __str__ = str.__str__


SystemOrStr: TypeAlias = Annotated[System | str, open_enum_validator(System)]
