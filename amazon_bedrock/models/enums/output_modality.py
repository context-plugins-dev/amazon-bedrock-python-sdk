from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputModality(str, Enum):
    TEXT = "TEXT"
    IMAGE = "IMAGE"
    EMBEDDING = "EMBEDDING"

    __str__ = str.__str__


OutputModalityOrStr: TypeAlias = Annotated[OutputModality | str, open_enum_validator(OutputModality)]
