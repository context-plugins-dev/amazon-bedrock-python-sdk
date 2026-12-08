from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .gateway_target import GatewayTarget, GatewayTargetDict


class SynchronizeGatewayTargetsResponse(SdkBaseModel):
    targets: Optional[list[GatewayTarget]] = UNSET
    """The gateway targets for synchronization."""


class SynchronizeGatewayTargetsResponseDict(TypedDict):
    targets: NotRequired[list[GatewayTargetDict]]
