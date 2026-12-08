from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .descriptors import Descriptors, DescriptorsDict
from .enums.descriptor_type import DescriptorTypeOrStr
from .enums.status_registry_record_summary import StatusRegistryRecordSummaryOrStr


class RegistryRecordSummary(SdkBaseModel):
    registry_arn: str = Field(alias="registryArn")
    """The Amazon Resource Name (ARN) of the registry that this record belongs to."""

    record_arn: str = Field(alias="recordArn")
    """The Amazon Resource Name (ARN) of the registry record."""

    record_id: str = Field(alias="recordId")
    """The unique identifier of the registry record."""

    name: str
    """The name of the registry record."""

    description: Optional[str] = UNSET
    """A description of the registry record."""

    descriptor_type: DescriptorTypeOrStr = Field(alias="descriptorType")
    """The type of descriptor associated with this registry record."""

    descriptors: Descriptors
    version: str
    """The version of the registry record."""

    status: StatusRegistryRecordSummaryOrStr
    """The current status of the registry record."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The date and time when the registry record was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The date and time when the registry record was last updated."""


class RegistryRecordSummaryDict(TypedDict):
    registry_arn: str
    record_arn: str
    record_id: str
    name: str
    description: NotRequired[str]
    descriptor_type: DescriptorTypeOrStr
    descriptors: DescriptorsDict
    version: str
    status: StatusRegistryRecordSummaryOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
