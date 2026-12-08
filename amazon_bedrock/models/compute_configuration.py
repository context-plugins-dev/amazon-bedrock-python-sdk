from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ec2_configuration import Ec2Configuration, Ec2ConfigurationDict


class ComputeConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    ec2_configuration: Optional[Ec2Configuration] = Field(default=UNSET, alias="ec2Configuration")


class ComputeConfigurationDict(TypedDict):
    ec2_configuration: NotRequired[Ec2ConfigurationDict]
