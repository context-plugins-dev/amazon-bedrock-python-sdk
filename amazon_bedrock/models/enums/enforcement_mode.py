from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnforcementMode(str, Enum):
    """The current enforcement mode of the policy."""

    ACTIVE = "ACTIVE"
    LOG_ONLY = "LOG_ONLY"

    __str__ = str.__str__


EnforcementModeOrStr: TypeAlias = Annotated[EnforcementMode | str, open_enum_validator(EnforcementMode)]
