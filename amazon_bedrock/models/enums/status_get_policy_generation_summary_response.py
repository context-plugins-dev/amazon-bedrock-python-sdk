from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusGetPolicyGenerationSummaryResponse(str, Enum):
    """The current status of the policy generation request."""

    GENERATING = "GENERATING"
    GENERATED = "GENERATED"
    GENERATE_FAILED = "GENERATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusGetPolicyGenerationSummaryResponseOrStr: TypeAlias = Annotated[
    StatusGetPolicyGenerationSummaryResponse | str, open_enum_validator(StatusGetPolicyGenerationSummaryResponse)
]
