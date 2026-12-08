from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OperatorMatchModelEntry(str, Enum):
    """The operator to use when comparing the requested model to the value: StringEquals – Requires an exact match.
    StringLike – Supports wildcard patterns using * and ?. This is the default."""

    STRING_EQUALS = "StringEquals"
    STRING_LIKE = "StringLike"

    __str__ = str.__str__


OperatorMatchModelEntryOrStr: TypeAlias = Annotated[
    OperatorMatchModelEntry | str, open_enum_validator(OperatorMatchModelEntry)
]
