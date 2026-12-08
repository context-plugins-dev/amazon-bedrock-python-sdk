from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_target import CapacityReservationTarget, CapacityReservationTargetDict
from .enums.capacity_reservation_preference import CapacityReservationPreferenceOrStr


class CapacityReservationSpecification(SdkBaseModel):
    capacity_reservation_preference: Optional[CapacityReservationPreferenceOrStr] = Field(
        default=UNSET, alias="capacityReservationPreference"
    )
    """The Capacity Reservation preference for the instances."""

    capacity_reservation_target: Optional[CapacityReservationTarget] = Field(
        default=UNSET, alias="capacityReservationTarget"
    )


class CapacityReservationSpecificationDict(TypedDict):
    capacity_reservation_preference: NotRequired[CapacityReservationPreferenceOrStr]
    capacity_reservation_target: NotRequired[CapacityReservationTargetDict]
