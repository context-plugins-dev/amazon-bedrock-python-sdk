from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRetrievalInstructionSummary(str, Enum):
    """Whether the instruction can be used. Only ACTIVE is resolvable at retrieval time."""

    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"

    __str__ = str.__str__


StatusRetrievalInstructionSummaryOrStr: TypeAlias = Annotated[
    StatusRetrievalInstructionSummary | str, open_enum_validator(StatusRetrievalInstructionSummary)
]
