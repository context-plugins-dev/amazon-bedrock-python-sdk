from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ExpectedResult(str, Enum):
    """The expected outcome when this scenario is evaluated against the policy (e.g., PASS, FAIL, VIOLATION)."""

    VALID = "VALID"
    INVALID = "INVALID"
    SATISFIABLE = "SATISFIABLE"
    IMPOSSIBLE = "IMPOSSIBLE"
    TRANSLATION_AMBIGUOUS = "TRANSLATION_AMBIGUOUS"
    TOO_COMPLEX = "TOO_COMPLEX"
    NO_TRANSLATION = "NO_TRANSLATION"

    __str__ = str.__str__


ExpectedResultOrStr: TypeAlias = Annotated[ExpectedResult | str, open_enum_validator(ExpectedResult)]
