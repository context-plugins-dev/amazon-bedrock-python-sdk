from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_reservation_specification import CapacityReservationSpecification, CapacityReservationSpecificationDict
from .enums.monitoring import MonitoringOrStr
from .enums.operating_system import OperatingSystemOrStr
from .ephemeral_block_device_mapping import EphemeralBlockDeviceMapping, EphemeralBlockDeviceMappingDict
from .instance_requirements import InstanceRequirements, InstanceRequirementsDict
from .license_specification import LicenseSpecification, LicenseSpecificationDict


class LaunchParameters(SdkBaseModel):
    operating_system: OperatingSystemOrStr = Field(alias="operatingSystem")
    """The operating system and CPU architecture for the instances."""

    instance_requirements: InstanceRequirements = Field(alias="instanceRequirements")
    ephemeral_volumes: Optional[list[EphemeralBlockDeviceMapping]] = Field(default=UNSET, alias="ephemeralVolumes")
    """The block device mappings for instance store (ephemeral) volumes. You can specify up to five mappings."""

    monitoring: Optional[MonitoringOrStr] = UNSET
    """The monitoring level for the instances."""

    license_specifications: Optional[list[LicenseSpecification]] = Field(default=UNSET, alias="licenseSpecifications")
    """The license configurations to associate with the instances. You can specify up to five configurations."""

    capacity_reservation_specification: Optional[CapacityReservationSpecification] = Field(
        default=UNSET, alias="capacityReservationSpecification"
    )
    ssh_key_name: Optional[str] = Field(default=UNSET, alias="sshKeyName")
    """The name of the SSH key pair to configure on the instances for SSH connectivity."""

    instance_profile_arn: Optional[str] = Field(default=UNSET, alias="instanceProfileArn")
    """The Amazon Resource Name (ARN) of the IAM instance profile to associate with launched instances. If provided,
    this overrides the default instance profile."""

    propagated_tags: Optional[dict[str, str]] = Field(default=UNSET, alias="propagatedTags")
    """The tags to propagate to all Amazon EC2 resources (instances, volumes, and network interfaces) that the capacity
    provider creates."""


class LaunchParametersDict(TypedDict):
    operating_system: OperatingSystemOrStr
    instance_requirements: InstanceRequirementsDict
    ephemeral_volumes: NotRequired[list[EphemeralBlockDeviceMappingDict]]
    monitoring: NotRequired[MonitoringOrStr]
    license_specifications: NotRequired[list[LicenseSpecificationDict]]
    capacity_reservation_specification: NotRequired[CapacityReservationSpecificationDict]
    ssh_key_name: NotRequired[str]
    instance_profile_arn: NotRequired[str]
    propagated_tags: NotRequired[dict[str, str]]
