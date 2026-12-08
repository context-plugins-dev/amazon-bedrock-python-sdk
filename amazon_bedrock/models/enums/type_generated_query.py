from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGeneratedQuery(str, Enum):
    """The type of transformed query."""

    REDSHIFT_SQL = "REDSHIFT_SQL"

    __str__ = str.__str__


TypeGeneratedQueryOrStr: TypeAlias = Annotated[TypeGeneratedQuery | str, open_enum_validator(TypeGeneratedQuery)]
