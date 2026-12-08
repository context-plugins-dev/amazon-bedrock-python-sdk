from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_delete_gateway_target_response import StatusDeleteGatewayTargetResponseOrStr


class DeleteGatewayTargetResponse(SdkBaseModel):
    gateway_arn: str = Field(alias="gatewayArn")
    """The Amazon Resource Name (ARN) of the gateway."""

    target_id: str = Field(alias="targetId")
    """The unique identifier of the deleted gateway target."""

    status: StatusDeleteGatewayTargetResponseOrStr
    """The current status of the gateway target deletion."""

    status_reasons: Optional[list[str]] = Field(default=UNSET, alias="statusReasons")
    """The reasons for the current status of the gateway target deletion."""


class DeleteGatewayTargetResponseDict(TypedDict):
    gateway_arn: str
    target_id: str
    status: StatusDeleteGatewayTargetResponseOrStr
    status_reasons: NotRequired[list[str]]
