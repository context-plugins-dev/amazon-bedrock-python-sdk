from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListBrowsers(str, Enum):
    SYSTEM = "SYSTEM"
    CUSTOM = "CUSTOM"

    __str__ = str.__str__


TypeListBrowsersOrStr: TypeAlias = Annotated[TypeListBrowsers | str, open_enum_validator(TypeListBrowsers)]
