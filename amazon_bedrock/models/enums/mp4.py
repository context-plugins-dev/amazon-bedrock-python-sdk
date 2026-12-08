from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Mp4(str, Enum):
    IMAGE = "IMAGE"
    DOCUMENT = "DOCUMENT"
    AUDIO = "AUDIO"
    VIDEO = "VIDEO"

    __str__ = str.__str__


Mp4OrStr: TypeAlias = Annotated[Mp4 | str, open_enum_validator(Mp4)]
