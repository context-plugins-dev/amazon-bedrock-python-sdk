from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityReservationTarget(SdkBaseModel):
    capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="capacityReservationId")
    """The ID of the Capacity Reservation in which to run the instances."""

    capacity_reservation_resource_group_arn: Optional[str] = Field(
        default=UNSET, alias="capacityReservationResourceGroupArn"
    )
    """The Amazon Resource Name (ARN) of the Capacity Reservation resource group in which to run the instances."""


class CapacityReservationTargetDict(TypedDict):
    capacity_reservation_id: NotRequired[str]
    capacity_reservation_resource_group_arn: NotRequired[str]
