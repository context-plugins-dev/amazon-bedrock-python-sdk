from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AggregatedTestFindingsResult(str, Enum):
    """A summary of all test findings, aggregated to provide an overall assessment of policy quality and correctness."""

    VALID = "VALID"
    INVALID = "INVALID"
    SATISFIABLE = "SATISFIABLE"
    IMPOSSIBLE = "IMPOSSIBLE"
    TRANSLATION_AMBIGUOUS = "TRANSLATION_AMBIGUOUS"
    TOO_COMPLEX = "TOO_COMPLEX"
    NO_TRANSLATION = "NO_TRANSLATION"

    __str__ = str.__str__


AggregatedTestFindingsResultOrStr: TypeAlias = Annotated[
    AggregatedTestFindingsResult | str, open_enum_validator(AggregatedTestFindingsResult)
]
