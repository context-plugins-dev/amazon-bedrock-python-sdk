from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CapacityReservationPreference(str, Enum):
    """The Capacity Reservation preference for the instances."""

    CAPACITY_RESERVATIONS_ONLY = "capacity-reservations-only"
    OPEN = "open"
    NONE = "none"

    __str__ = str.__str__


CapacityReservationPreferenceOrStr: TypeAlias = Annotated[
    CapacityReservationPreference | str, open_enum_validator(CapacityReservationPreference)
]
