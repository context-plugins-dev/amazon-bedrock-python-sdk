from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CategoryGuardrailChecksContentFilterResultEntry(str, Enum):
    """The content filter category that was evaluated."""

    VIOLENCE = "VIOLENCE"
    HATE = "HATE"
    SEXUAL = "SEXUAL"
    MISCONDUCT = "MISCONDUCT"
    INSULTS = "INSULTS"

    __str__ = str.__str__


CategoryGuardrailChecksContentFilterResultEntryOrStr: TypeAlias = Annotated[
    CategoryGuardrailChecksContentFilterResultEntry | str,
    open_enum_validator(CategoryGuardrailChecksContentFilterResultEntry),
]
