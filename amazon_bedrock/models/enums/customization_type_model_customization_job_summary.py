from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CustomizationTypeModelCustomizationJobSummary(str, Enum):
    """Specifies whether to carry out continued pre-training of a model or whether to fine-tune it. For more
    information, see Custom models."""

    FINE_TUNING = "FINE_TUNING"
    CONTINUED_PRE_TRAINING = "CONTINUED_PRE_TRAINING"
    DISTILLATION = "DISTILLATION"
    REINFORCEMENT_FINE_TUNING = "REINFORCEMENT_FINE_TUNING"
    IMPORTED = "IMPORTED"

    __str__ = str.__str__


CustomizationTypeModelCustomizationJobSummaryOrStr: TypeAlias = Annotated[
    CustomizationTypeModelCustomizationJobSummary | str,
    open_enum_validator(CustomizationTypeModelCustomizationJobSummary),
]
