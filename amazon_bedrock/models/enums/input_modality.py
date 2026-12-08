from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputModality(str, Enum):
    TEXT = "TEXT"
    IMAGE = "IMAGE"
    EMBEDDING = "EMBEDDING"

    __str__ = str.__str__


InputModalityOrStr: TypeAlias = Annotated[InputModality | str, open_enum_validator(InputModality)]
