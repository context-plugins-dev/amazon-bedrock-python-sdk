from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_vpc_resource import ManagedVpcResource, ManagedVpcResourceDict
from .self_managed_lattice_resource import SelfManagedLatticeResource, SelfManagedLatticeResourceDict


class PrivateEndpoint(SdkBaseModel):
    """Exactly one member is set."""

    self_managed_lattice_resource: Optional[SelfManagedLatticeResource] = Field(
        default=UNSET, alias="selfManagedLatticeResource"
    )
    """Exactly one member is set."""

    managed_vpc_resource: Optional[ManagedVpcResource] = Field(default=UNSET, alias="managedVpcResource")


class PrivateEndpointDict(TypedDict):
    self_managed_lattice_resource: NotRequired[SelfManagedLatticeResourceDict]
    managed_vpc_resource: NotRequired[ManagedVpcResourceDict]
