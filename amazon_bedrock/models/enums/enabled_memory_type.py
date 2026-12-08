from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnabledMemoryType(str, Enum):
    SESSION_SUMMARY = "SESSION_SUMMARY"

    __str__ = str.__str__


EnabledMemoryTypeOrStr: TypeAlias = Annotated[EnabledMemoryType | str, open_enum_validator(EnabledMemoryType)]
