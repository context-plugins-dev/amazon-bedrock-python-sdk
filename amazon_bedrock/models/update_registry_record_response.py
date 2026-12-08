from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .descriptors import Descriptors, DescriptorsDict
from .enums.descriptor_type_update_registry_record_response import DescriptorTypeUpdateRegistryRecordResponseOrStr
from .enums.status_update_registry_record_response import StatusUpdateRegistryRecordResponseOrStr
from .enums.synchronization_type_update_registry_record_response import (
    SynchronizationTypeUpdateRegistryRecordResponseOrStr,
)
from .synchronization_configuration import SynchronizationConfiguration, SynchronizationConfigurationDict


class UpdateRegistryRecordResponse(SdkBaseModel):
    registry_arn: str = Field(alias="registryArn")
    """The Amazon Resource Name (ARN) of the registry that contains the updated record."""

    record_arn: str = Field(alias="recordArn")
    """The Amazon Resource Name (ARN) of the updated registry record."""

    record_id: str = Field(alias="recordId")
    """The unique identifier of the updated registry record."""

    name: str
    """The name of the updated registry record."""

    description: Optional[str] = UNSET
    """The description of the updated registry record."""

    descriptor_type: DescriptorTypeUpdateRegistryRecordResponseOrStr = Field(alias="descriptorType")
    """The descriptor type of the updated registry record. Possible values are MCP, A2A, CUSTOM, and AGENT_SKILLS."""

    descriptors: Descriptors
    record_version: Optional[str] = Field(default=UNSET, alias="recordVersion")
    """The version of the updated registry record."""

    status: StatusUpdateRegistryRecordResponseOrStr
    """The current status of the updated registry record. Possible values include CREATING, DRAFT, APPROVED,
    PENDING_APPROVAL, REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the registry record was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the registry record was last updated."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the current status of the updated registry record."""

    synchronization_type: Optional[SynchronizationTypeUpdateRegistryRecordResponseOrStr] = Field(
        default=UNSET, alias="synchronizationType"
    )
    """The synchronization type of the updated registry record."""

    synchronization_configuration: Optional[SynchronizationConfiguration] = Field(
        default=UNSET, alias="synchronizationConfiguration"
    )


class UpdateRegistryRecordResponseDict(TypedDict):
    registry_arn: str
    record_arn: str
    record_id: str
    name: str
    description: NotRequired[str]
    descriptor_type: DescriptorTypeUpdateRegistryRecordResponseOrStr
    descriptors: DescriptorsDict
    record_version: NotRequired[str]
    status: StatusUpdateRegistryRecordResponseOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status_reason: NotRequired[str]
    synchronization_type: NotRequired[SynchronizationTypeUpdateRegistryRecordResponseOrStr]
    synchronization_configuration: NotRequired[SynchronizationConfigurationDict]
