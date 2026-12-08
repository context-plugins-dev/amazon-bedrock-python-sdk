from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IncludedData(str, Enum):
    ALL_DATA = "ALL_DATA"
    METADATA_ONLY = "METADATA_ONLY"

    __str__ = str.__str__


IncludedDataOrStr: TypeAlias = Annotated[IncludedData | str, open_enum_validator(IncludedData)]
