from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterceptionPoint(str, Enum):
    REQUEST = "REQUEST"
    RESPONSE = "RESPONSE"

    __str__ = str.__str__


InterceptionPointOrStr: TypeAlias = Annotated[InterceptionPoint | str, open_enum_validator(InterceptionPoint)]
