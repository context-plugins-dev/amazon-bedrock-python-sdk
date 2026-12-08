from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_delete_gateway_response import StatusDeleteGatewayResponseOrStr


class DeleteGatewayResponse(SdkBaseModel):
    gateway_id: str = Field(alias="gatewayId")
    """The unique identifier of the deleted gateway."""

    status: StatusDeleteGatewayResponseOrStr
    """The current status of the gateway deletion."""

    status_reasons: Optional[list[str]] = Field(default=UNSET, alias="statusReasons")
    """The reasons for the current status of the gateway deletion."""


class DeleteGatewayResponseDict(TypedDict):
    gateway_id: str
    status: StatusDeleteGatewayResponseOrStr
    status_reasons: NotRequired[list[str]]
