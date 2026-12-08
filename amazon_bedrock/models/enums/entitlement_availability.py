from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EntitlementAvailability(str, Enum):
    """Entitlement availability."""

    AVAILABLE = "AVAILABLE"
    NOT_AVAILABLE = "NOT_AVAILABLE"

    __str__ = str.__str__


EntitlementAvailabilityOrStr: TypeAlias = Annotated[
    EntitlementAvailability | str, open_enum_validator(EntitlementAvailability)
]
