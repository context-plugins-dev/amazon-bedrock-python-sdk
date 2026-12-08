from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Png(str, Enum):
    IMAGE = "IMAGE"
    DOCUMENT = "DOCUMENT"
    AUDIO = "AUDIO"
    VIDEO = "VIDEO"

    __str__ = str.__str__


PngOrStr: TypeAlias = Annotated[Png | str, open_enum_validator(Png)]
