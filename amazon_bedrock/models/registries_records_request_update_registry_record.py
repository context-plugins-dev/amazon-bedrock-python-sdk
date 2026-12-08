from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.descriptor_type_registries_records_request_update_registry_record import (
    DescriptorTypeRegistriesRecordsRequestUpdateRegistryRecordOrStr,
)
from .updated_description import UpdatedDescription, UpdatedDescriptionDict
from .updated_descriptors import UpdatedDescriptors, UpdatedDescriptorsDict
from .updated_synchronization_configuration import (
    UpdatedSynchronizationConfiguration,
    UpdatedSynchronizationConfigurationDict,
)
from .updated_synchronization_type import UpdatedSynchronizationType, UpdatedSynchronizationTypeDict


class RegistriesRecordsRequestUpdateRegistryRecord(SdkBaseModel):
    name: Optional[str] = UNSET
    """The updated name for the registry record."""

    description: Optional[UpdatedDescription] = UNSET
    descriptor_type: Optional[DescriptorTypeRegistriesRecordsRequestUpdateRegistryRecordOrStr] = Field(
        default=UNSET, alias="descriptorType"
    )
    """The updated descriptor type for the registry record. Changing the descriptor type may require updating the
    descriptors field to match the new type's schema requirements."""

    descriptors: Optional[UpdatedDescriptors] = UNSET
    record_version: Optional[str] = Field(default=UNSET, alias="recordVersion")
    """The version of the registry record for optimistic locking. If provided, it must match the current version of the
    record. The service automatically increments the version after a successful update."""

    synchronization_type: Optional[UpdatedSynchronizationType] = Field(default=UNSET, alias="synchronizationType")
    synchronization_configuration: Optional[UpdatedSynchronizationConfiguration] = Field(
        default=UNSET, alias="synchronizationConfiguration"
    )
    trigger_synchronization: Optional[bool] = Field(default=UNSET, alias="triggerSynchronization")
    """Whether to trigger synchronization using the stored or provided configuration. When set to true, the service will
    synchronize the record metadata from the configured external source."""


class RegistriesRecordsRequestUpdateRegistryRecordDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[UpdatedDescriptionDict]
    descriptor_type: NotRequired[DescriptorTypeRegistriesRecordsRequestUpdateRegistryRecordOrStr]
    descriptors: NotRequired[UpdatedDescriptorsDict]
    record_version: NotRequired[str]
    synchronization_type: NotRequired[UpdatedSynchronizationTypeDict]
    synchronization_configuration: NotRequired[UpdatedSynchronizationConfigurationDict]
    trigger_synchronization: NotRequired[bool]
