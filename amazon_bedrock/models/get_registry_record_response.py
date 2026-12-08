from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .descriptors import Descriptors, DescriptorsDict
from .enums.descriptor_type_amazon_bedrock_records_api import DescriptorTypeAmazonBedrockRecordsApiOrStr
from .enums.status_get_registry_record_response import StatusGetRegistryRecordResponseOrStr
from .enums.synchronization_type import SynchronizationTypeOrStr
from .synchronization_configuration import SynchronizationConfiguration, SynchronizationConfigurationDict


class GetRegistryRecordResponse(SdkBaseModel):
    registry_arn: str = Field(alias="registryArn")
    """The Amazon Resource Name (ARN) of the registry that contains the record."""

    record_arn: str = Field(alias="recordArn")
    """The Amazon Resource Name (ARN) of the registry record."""

    record_id: str = Field(alias="recordId")
    """The unique identifier of the registry record."""

    name: str
    """The name of the registry record."""

    description: Optional[str] = UNSET
    """The description of the registry record."""

    descriptor_type: DescriptorTypeAmazonBedrockRecordsApiOrStr = Field(alias="descriptorType")
    """The descriptor type of the registry record. Possible values are MCP, A2A, CUSTOM, and AGENT_SKILLS."""

    descriptors: Descriptors
    record_version: Optional[str] = Field(default=UNSET, alias="recordVersion")
    """The version of the registry record."""

    status: StatusGetRegistryRecordResponseOrStr
    """The current status of the registry record. Possible values include CREATING, DRAFT, APPROVED, PENDING_APPROVAL,
    REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED. A record transitions from CREATING to DRAFT, then
    to PENDING_APPROVAL (via SubmitRegistryRecordForApproval), and finally to APPROVED upon approval."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the registry record was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the registry record was last updated."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """The reason for the current status, typically set when the status is a failure state."""

    synchronization_type: Optional[SynchronizationTypeOrStr] = Field(default=UNSET, alias="synchronizationType")
    """The type of synchronization used for this record."""

    synchronization_configuration: Optional[SynchronizationConfiguration] = Field(
        default=UNSET, alias="synchronizationConfiguration"
    )


class GetRegistryRecordResponseDict(TypedDict):
    registry_arn: str
    record_arn: str
    record_id: str
    name: str
    description: NotRequired[str]
    descriptor_type: DescriptorTypeAmazonBedrockRecordsApiOrStr
    descriptors: DescriptorsDict
    record_version: NotRequired[str]
    status: StatusGetRegistryRecordResponseOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    status_reason: NotRequired[str]
    synchronization_type: NotRequired[SynchronizationTypeOrStr]
    synchronization_configuration: NotRequired[SynchronizationConfigurationDict]
