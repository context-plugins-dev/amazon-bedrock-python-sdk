from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.endpoint_ip_address_type import EndpointIpAddressTypeOrStr


class ManagedVpcResource(SdkBaseModel):
    vpc_identifier: str = Field(alias="vpcIdentifier")
    """The ID of the VPC that contains your private resource."""

    subnet_ids: list[str] = Field(alias="subnetIds")
    """The subnet IDs within the VPC where the VPC Lattice resource gateway is placed."""

    endpoint_ip_address_type: EndpointIpAddressTypeOrStr = Field(alias="endpointIpAddressType")
    """The IP address type for the resource configuration endpoint."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="securityGroupIds")
    """The security group IDs to associate with the VPC Lattice resource gateway. If not specified, the default security
    group for the VPC is used."""

    tags: Optional[dict[str, str]] = UNSET
    """Tags to apply to the managed VPC Lattice resource gateway."""

    routing_domain: Optional[str] = Field(default=UNSET, alias="routingDomain")
    """An intermediate domain to use as the resource configuration endpoint instead of the actual target domain. Use
    this when you want to route traffic through an intermediate component such as a VPC endpoint or internal load
    balancer. For more information, see xref:lattice-vpc-egress-routing-domain[Route traffic through an intermediate
    domain]."""


class ManagedVpcResourceDict(TypedDict):
    vpc_identifier: str
    subnet_ids: list[str]
    endpoint_ip_address_type: EndpointIpAddressTypeOrStr
    security_group_ids: NotRequired[list[str]]
    tags: NotRequired[dict[str, str]]
    routing_domain: NotRequired[str]
