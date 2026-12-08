from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Confidence(str, Enum):
    """The confidence level regarding the content detected in the filter by the Guardrail."""

    NONE = "NONE"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


ConfidenceOrStr: TypeAlias = Annotated[Confidence | str, open_enum_validator(Confidence)]
