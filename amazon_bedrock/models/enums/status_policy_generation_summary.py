from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPolicyGenerationSummary(str, Enum):
    """The current status of this policy generation request."""

    GENERATING = "GENERATING"
    GENERATED = "GENERATED"
    GENERATE_FAILED = "GENERATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusPolicyGenerationSummaryOrStr: TypeAlias = Annotated[
    StatusPolicyGenerationSummary | str, open_enum_validator(StatusPolicyGenerationSummary)
]
