from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Searchability(str, Enum):
    """Specifies whether the custom metadata field is searchable. Valid values: ENABLED – The field is searchable.
    DISABLED – The field is not searchable."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


SearchabilityOrStr: TypeAlias = Annotated[Searchability | str, open_enum_validator(Searchability)]
