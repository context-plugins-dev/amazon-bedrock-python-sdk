from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Inclusion(str, Enum):
    """Specifies whether to include or exclude the table during query generation. If you specify EXCLUDE, the table will
    be ignored. If you specify INCLUDE, all other tables will be ignored."""

    INCLUDE = "INCLUDE"
    EXCLUDE = "EXCLUDE"

    __str__ = str.__str__


InclusionOrStr: TypeAlias = Annotated[Inclusion | str, open_enum_validator(Inclusion)]
