from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CommitmentDurationProvisionedModelSummary(str, Enum):
    """The duration for which the Provisioned Throughput was committed."""

    ONE_MONTH = "OneMonth"
    SIX_MONTHS = "SixMonths"

    __str__ = str.__str__


CommitmentDurationProvisionedModelSummaryOrStr: TypeAlias = Annotated[
    CommitmentDurationProvisionedModelSummary | str, open_enum_validator(CommitmentDurationProvisionedModelSummary)
]
