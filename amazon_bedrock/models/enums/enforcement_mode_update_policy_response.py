from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnforcementModeUpdatePolicyResponse(str, Enum):
    """The current enforcement mode of the updated policy."""

    ACTIVE = "ACTIVE"
    LOG_ONLY = "LOG_ONLY"

    __str__ = str.__str__


EnforcementModeUpdatePolicyResponseOrStr: TypeAlias = Annotated[
    EnforcementModeUpdatePolicyResponse | str, open_enum_validator(EnforcementModeUpdatePolicyResponse)
]
