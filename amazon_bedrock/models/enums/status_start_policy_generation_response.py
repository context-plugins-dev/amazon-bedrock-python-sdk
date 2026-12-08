from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusStartPolicyGenerationResponse(str, Enum):
    """The initial status of the policy generation request."""

    GENERATING = "GENERATING"
    GENERATED = "GENERATED"
    GENERATE_FAILED = "GENERATE_FAILED"
    DELETE_FAILED = "DELETE_FAILED"

    __str__ = str.__str__


StatusStartPolicyGenerationResponseOrStr: TypeAlias = Annotated[
    StatusStartPolicyGenerationResponse | str, open_enum_validator(StatusStartPolicyGenerationResponse)
]
