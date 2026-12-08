from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasoningEffort(str, Enum):
    """Level of reasoning effort applied during RFT training. Higher values may improve response quality but increase
    training time."""

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

    __str__ = str.__str__


ReasoningEffortOrStr: TypeAlias = Annotated[ReasoningEffort | str, open_enum_validator(ReasoningEffort)]
