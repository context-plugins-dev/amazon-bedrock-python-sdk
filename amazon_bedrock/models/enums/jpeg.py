from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Jpeg(str, Enum):
    IMAGE = "IMAGE"
    DOCUMENT = "DOCUMENT"
    AUDIO = "AUDIO"
    VIDEO = "VIDEO"

    __str__ = str.__str__


JpegOrStr: TypeAlias = Annotated[Jpeg | str, open_enum_validator(Jpeg)]
