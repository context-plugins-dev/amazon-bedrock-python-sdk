from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.protocol_knowledgebases_vpcconfigurations_request import ProtocolKnowledgebasesVpcconfigurationsRequestOrStr
from .enums.resolution_mode_knowledgebases_vpcconfigurations_request import (
    ResolutionModeKnowledgebasesVpcconfigurationsRequestOrStr,
)


class KnowledgebasesVpcconfigurationsRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token
    matches a previous request, the service ignores the request but does not return an error."""

    vpc_id: str = Field(alias="vpcId")
    """The identifier of the VPC that the knowledge base connects through to reach the resource."""

    subnet_ids: list[str] = Field(alias="subnetIds")
    """The subnets, in the VPC identified by vpcId, that the knowledge base uses to connect to the resource."""

    resource_target: str = Field(alias="resourceTarget")
    """The private IPv4 address or DNS name of the resource you want the knowledge base to reach. The target must be
    privately reachable from inside your VPC, such as an internal load balancer or a private IP. The following are not
    supported: Internet-facing endpoints Loopback addresses Link-local addresses Wildcard addresses Multicast addresses
    IPv6 literals"""

    port: int
    """The port on which to reach the resource."""

    protocol: ProtocolKnowledgebasesVpcconfigurationsRequestOrStr
    """The protocol used to connect to the resource. Specify HTTP for plaintext or HTTPS for TLS. When you specify
    HTTPS, you must also provide tlsServerName."""

    resolution_mode: ResolutionModeKnowledgebasesVpcconfigurationsRequestOrStr = Field(alias="resolutionMode")
    """Controls how a domain-name resourceTarget is resolved. This applies only when the target is a domain name; it has
    no effect for IP-address targets, which have no name to resolve. In all cases the resolved address must be reachable
    from inside your VPC. Valid values: IN_VPC (default, recommended) – The target domain name is resolved privately,
    using the DNS resolvers of the VPC, such as private Route 53 hosted zones or on-premises DNS reachable from the VPC.
    Use this for targets that are private to your VPC, such as internal load balancers, private hosted-zone names, or
    on-premises hosts. PUBLI"""

    host_header: Optional[str] = Field(default=UNSET, alias="hostHeader")
    """An optional HTTP Host header value to send when invoking the resource. Set this only if your resource (or an
    upstream router or ingress) routes by the Host header and that host differs from the target. This setting is
    independent of tlsServerName."""

    tls_server_name: Optional[str] = Field(default=UNSET, alias="tlsServerName")
    """The expected TLS server name. The service matches this value against the Subject Alternative Names on your
    resource's TLS certificate during invocation. This field is required when protocol is HTTPS. Set it to a hostname on
    your certificate, such as app.internal.example.com. You can use a single leftmost wildcard, such as *.example.com.
    The value must be a hostname without a port."""

    name: Optional[str] = UNSET
    """An optional human-readable name for the VPC configuration. If you don't specify a name, the VPC configuration has
    no name."""

    description: Optional[str] = UNSET
    """An optional description of the VPC configuration. If you don't specify a description, the VPC configuration has
    no description."""


class KnowledgebasesVpcconfigurationsRequestDict(TypedDict):
    client_token: NotRequired[str]
    vpc_id: str
    subnet_ids: list[str]
    resource_target: str
    port: int
    protocol: ProtocolKnowledgebasesVpcconfigurationsRequestOrStr
    resolution_mode: ResolutionModeKnowledgebasesVpcconfigurationsRequestOrStr
    host_header: NotRequired[str]
    tls_server_name: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
