from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ephemeral_ebs_volume_configuration import EphemeralEbsVolumeConfiguration, EphemeralEbsVolumeConfigurationDict


class EphemeralBlockDeviceMapping(SdkBaseModel):
    device_name: Optional[str] = Field(default=UNSET, alias="deviceName")
    """The device name, for example /dev/sdh or xvdh."""

    virtual_name: Optional[str] = Field(default=UNSET, alias="virtualName")
    """The virtual device name (ephemeralN). Instance store volumes are numbered starting from 0. The number of
    available instance store volumes depends on the instance type. After you connect to the instance, you must mount the
    volume."""

    ebs: Optional[EphemeralEbsVolumeConfiguration] = UNSET


class EphemeralBlockDeviceMappingDict(TypedDict):
    device_name: NotRequired[str]
    virtual_name: NotRequired[str]
    ebs: NotRequired[EphemeralEbsVolumeConfigurationDict]
