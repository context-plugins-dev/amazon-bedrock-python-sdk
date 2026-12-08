from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InclusionQueryGenerationColumn(str, Enum):
    """Specifies whether to include or exclude the column during query generation. If you specify EXCLUDE, the column
    will be ignored. If you specify INCLUDE, all other columns in the table will be ignored."""

    INCLUDE = "INCLUDE"
    EXCLUDE = "EXCLUDE"

    __str__ = str.__str__


InclusionQueryGenerationColumnOrStr: TypeAlias = Annotated[
    InclusionQueryGenerationColumn | str, open_enum_validator(InclusionQueryGenerationColumn)
]
