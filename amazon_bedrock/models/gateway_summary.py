from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.authorizer_type import AuthorizerTypeOrStr
from .enums.protocol_type_gateway_summary import ProtocolTypeGatewaySummaryOrStr
from .enums.status_amazon_bedrock_gateways_api import StatusAmazonBedrockGatewaysApiOrStr


class GatewaySummary(SdkBaseModel):
    gateway_id: str = Field(alias="gatewayId")
    """The unique identifier of the gateway."""

    name: str
    """The name of the gateway."""

    status: StatusAmazonBedrockGatewaysApiOrStr
    """The current status of the gateway."""

    description: Optional[str] = UNSET
    """The description of the gateway."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the gateway was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the gateway was last updated."""

    authorizer_type: AuthorizerTypeOrStr = Field(alias="authorizerType")
    """The type of authorizer used by the gateway."""

    protocol_type: Optional[ProtocolTypeGatewaySummaryOrStr] = Field(default=UNSET, alias="protocolType")
    """The protocol type used by the gateway."""


class GatewaySummaryDict(TypedDict):
    gateway_id: str
    name: str
    status: StatusAmazonBedrockGatewaysApiOrStr
    description: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    authorizer_type: AuthorizerTypeOrStr
    protocol_type: NotRequired[ProtocolTypeGatewaySummaryOrStr]
