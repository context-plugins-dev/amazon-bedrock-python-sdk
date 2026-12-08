from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SelfManagedLatticeResource(SdkBaseModel):
    """Exactly one member is set."""

    resource_configuration_identifier: Optional[str] = Field(default=UNSET, alias="resourceConfigurationIdentifier")
    """The ARN or ID of the VPC Lattice resource configuration."""


class SelfManagedLatticeResourceDict(TypedDict):
    resource_configuration_identifier: NotRequired[str]
