from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ManagedResourceDetails(SdkBaseModel):
    domain: Optional[str] = UNSET
    """The domain associated with this managed resource."""

    resource_gateway_arn: Optional[str] = Field(default=UNSET, alias="resourceGatewayArn")
    """The ARN of the VPC Lattice resource gateway created in your account."""

    resource_association_arn: Optional[str] = Field(default=UNSET, alias="resourceAssociationArn")
    """The ARN of the service network resource association."""


class ManagedResourceDetailsDict(TypedDict):
    domain: NotRequired[str]
    resource_gateway_arn: NotRequired[str]
    resource_association_arn: NotRequired[str]
