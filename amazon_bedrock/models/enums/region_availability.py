from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RegionAvailability(str, Enum):
    """Region availability."""

    AVAILABLE = "AVAILABLE"
    NOT_AVAILABLE = "NOT_AVAILABLE"

    __str__ = str.__str__


RegionAvailabilityOrStr: TypeAlias = Annotated[RegionAvailability | str, open_enum_validator(RegionAvailability)]
