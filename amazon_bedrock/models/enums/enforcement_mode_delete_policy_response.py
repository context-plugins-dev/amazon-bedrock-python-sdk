from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnforcementModeDeletePolicyResponse(str, Enum):
    """The enforcement mode of the deleted policy."""

    ACTIVE = "ACTIVE"
    LOG_ONLY = "LOG_ONLY"

    __str__ = str.__str__


EnforcementModeDeletePolicyResponseOrStr: TypeAlias = Annotated[
    EnforcementModeDeletePolicyResponse | str, open_enum_validator(EnforcementModeDeletePolicyResponse)
]
