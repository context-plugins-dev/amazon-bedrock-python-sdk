from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CommitmentDuration(str, Enum):
    """Commitment duration of the Provisioned Throughput."""

    ONE_MONTH = "OneMonth"
    SIX_MONTHS = "SixMonths"

    __str__ = str.__str__


CommitmentDurationOrStr: TypeAlias = Annotated[CommitmentDuration | str, open_enum_validator(CommitmentDuration)]
