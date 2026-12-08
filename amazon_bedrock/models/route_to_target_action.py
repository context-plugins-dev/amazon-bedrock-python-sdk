from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .static_route import StaticRoute, StaticRouteDict
from .weighted_route import WeightedRoute, WeightedRouteDict


class RouteToTargetAction(SdkBaseModel):
    """Exactly one member is set."""

    static_route: Optional[StaticRoute] = Field(default=UNSET, alias="staticRoute")
    weighted_route: Optional[WeightedRoute] = Field(default=UNSET, alias="weightedRoute")


class RouteToTargetActionDict(TypedDict):
    static_route: NotRequired[StaticRouteDict]
    weighted_route: NotRequired[WeightedRouteDict]
