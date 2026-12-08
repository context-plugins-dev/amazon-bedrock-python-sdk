from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .port_range import PortRange, PortRangeDict


class AllowedPort(SdkBaseModel):
    """Exactly one member is set."""

    port: Optional[int] = UNSET
    """A single port that is reachable through the runtime's session URL."""

    port_range: Optional[PortRange] = Field(default=UNSET, alias="portRange")


class AllowedPortDict(TypedDict):
    port: NotRequired[int]
    port_range: NotRequired[PortRangeDict]
