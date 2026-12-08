from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EnforcementModeVariantJagszc(str, Enum):
    """The current enforcement mode of the policy."""

    ACTIVE = "ACTIVE"
    LOG_ONLY = "LOG_ONLY"

    __str__ = str.__str__


EnforcementModeVariantJagszcOrStr: TypeAlias = Annotated[
    EnforcementModeVariantJagszc | str, open_enum_validator(EnforcementModeVariantJagszc)
]
