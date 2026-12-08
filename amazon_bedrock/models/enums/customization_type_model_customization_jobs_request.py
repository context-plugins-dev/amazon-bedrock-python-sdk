from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomizationTypeModelCustomizationJobsRequest(str, Enum):
    """The customization type."""

    FINE_TUNING = "FINE_TUNING"
    CONTINUED_PRE_TRAINING = "CONTINUED_PRE_TRAINING"
    DISTILLATION = "DISTILLATION"
    REINFORCEMENT_FINE_TUNING = "REINFORCEMENT_FINE_TUNING"
    IMPORTED = "IMPORTED"

    __str__ = str.__str__


CustomizationTypeModelCustomizationJobsRequestOrStr: TypeAlias = Annotated[
    CustomizationTypeModelCustomizationJobsRequest | str,
    open_enum_validator(CustomizationTypeModelCustomizationJobsRequest),
]
