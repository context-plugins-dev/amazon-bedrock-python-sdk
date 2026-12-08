from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClaimMatchOperator(str, Enum):
    """Defines the relationship between the claim field value and the value or values you're matching for."""

    EQUALS = "EQUALS"
    CONTAINS = "CONTAINS"
    CONTAINS_ANY = "CONTAINS_ANY"

    __str__ = str.__str__


ClaimMatchOperatorOrStr: TypeAlias = Annotated[ClaimMatchOperator | str, open_enum_validator(ClaimMatchOperator)]
