from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomizationsSupported(str, Enum):
    FINE_TUNING = "FINE_TUNING"
    CONTINUED_PRE_TRAINING = "CONTINUED_PRE_TRAINING"
    DISTILLATION = "DISTILLATION"

    __str__ = str.__str__


CustomizationsSupportedOrStr: TypeAlias = Annotated[
    CustomizationsSupported | str, open_enum_validator(CustomizationsSupported)
]
