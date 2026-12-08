from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputStrength(str, Enum):
    """The strength of the content filter to apply to prompts. As you increase the filter strength, the likelihood of
    filtering harmful content increases and the probability of seeing harmful content in your application reduces."""

    NONE = "NONE"
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"

    __str__ = str.__str__


InputStrengthOrStr: TypeAlias = Annotated[InputStrength | str, open_enum_validator(InputStrength)]
