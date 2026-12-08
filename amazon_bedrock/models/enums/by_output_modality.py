from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ByOutputModality(str, Enum):
    TEXT = "TEXT"
    IMAGE = "IMAGE"
    EMBEDDING = "EMBEDDING"

    __str__ = str.__str__


ByOutputModalityOrStr: TypeAlias = Annotated[ByOutputModality | str, open_enum_validator(ByOutputModality)]
