from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeSexual(str, Enum):
    """The harmful category that the content filter is applied to."""

    SEXUAL = "SEXUAL"
    VIOLENCE = "VIOLENCE"
    HATE = "HATE"
    INSULTS = "INSULTS"
    MISCONDUCT = "MISCONDUCT"
    PROMPT_ATTACK = "PROMPT_ATTACK"

    __str__ = str.__str__


TypeSexualOrStr: TypeAlias = Annotated[TypeSexual | str, open_enum_validator(TypeSexual)]
