from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.protocol import ProtocolOrStr
from .enums.resolution_mode import ResolutionModeOrStr
from .enums.status_variant_jpmgtq import StatusVariantJpmgtqOrStr


class VpcConfigurationSummary(SdkBaseModel):
    vpc_configuration_id: str = Field(alias="vpcConfigurationId")
    """The unique identifier of the VPC configuration."""

    status: StatusVariantJpmgtqOrStr
    """The current lifecycle status of the VPC configuration."""

    status_message: Optional[str] = Field(default=UNSET, alias="statusMessage")
    """Additional detail about the current status, such as the cause of a failure."""

    vpc_id: str = Field(alias="vpcId")
    """The identifier of the VPC that the knowledge base connects through to reach the resource."""

    resource_target: str = Field(alias="resourceTarget")
    """The private IPv4 address or DNS name of the resource."""

    port: int
    """The port on which the resource is reached."""

    protocol: ProtocolOrStr
    """The protocol used to connect to the resource."""

    resolution_mode: ResolutionModeOrStr = Field(alias="resolutionMode")
    """Specifies how the resource target is resolved."""

    host_header: Optional[str] = Field(default=UNSET, alias="hostHeader")
    """The HTTP Host header value sent when invoking the resource, if configured."""

    tls_server_name: Optional[str] = Field(default=UNSET, alias="tlsServerName")
    """The expected TLS server name that the service matches against the Subject Alternative Names on the resource's TLS
    certificate. Present when protocol is HTTPS."""

    name: Optional[str] = UNSET
    """The human-readable name of the VPC configuration, if provided."""

    description: Optional[str] = UNSET
    """The description of the VPC configuration, if provided."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time at which the VPC configuration was created."""


class VpcConfigurationSummaryDict(TypedDict):
    vpc_configuration_id: str
    status: StatusVariantJpmgtqOrStr
    status_message: NotRequired[str]
    vpc_id: str
    resource_target: str
    port: int
    protocol: ProtocolOrStr
    resolution_mode: ResolutionModeOrStr
    host_header: NotRequired[str]
    tls_server_name: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    created_at: RFC3339DateTime
