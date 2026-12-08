from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomizationTypeGetCustomModelResponse(str, Enum):
    """The type of model customization."""

    FINE_TUNING = "FINE_TUNING"
    CONTINUED_PRE_TRAINING = "CONTINUED_PRE_TRAINING"
    DISTILLATION = "DISTILLATION"
    REINFORCEMENT_FINE_TUNING = "REINFORCEMENT_FINE_TUNING"
    IMPORTED = "IMPORTED"

    __str__ = str.__str__


CustomizationTypeGetCustomModelResponseOrStr: TypeAlias = Annotated[
    CustomizationTypeGetCustomModelResponse | str, open_enum_validator(CustomizationTypeGetCustomModelResponse)
]
