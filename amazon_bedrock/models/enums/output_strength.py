from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OutputStrength(str, Enum):
    """The strength of the content filter to apply to model responses. As you increase the filter strength, the
    likelihood of filtering harmful content increases and the probability of seeing harmful content in your application
    reduces."""

    NONE = "NONE"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


OutputStrengthOrStr: TypeAlias = Annotated[OutputStrength | str, open_enum_validator(OutputStrength)]
