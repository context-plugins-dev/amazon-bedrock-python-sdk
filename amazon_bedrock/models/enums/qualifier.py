from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Qualifier(str, Enum):
    GROUNDING_SOURCE = "grounding_source"
    QUERY = "query"
    GUARD_CONTENT = "guard_content"

    __str__ = str.__str__


QualifierOrStr: TypeAlias = Annotated[Qualifier | str, open_enum_validator(Qualifier)]
