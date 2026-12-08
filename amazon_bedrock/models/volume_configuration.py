from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_volume_configuration import EbsVolumeConfiguration, EbsVolumeConfigurationDict


class VolumeConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    ebs_configuration: Optional[EbsVolumeConfiguration] = Field(default=UNSET, alias="ebsConfiguration")


class VolumeConfigurationDict(TypedDict):
    ebs_configuration: NotRequired[EbsVolumeConfigurationDict]
