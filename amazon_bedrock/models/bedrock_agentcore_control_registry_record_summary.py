from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.descriptor_type_amazon_bedrock_records_api import DescriptorTypeAmazonBedrockRecordsApiOrStr
from .enums.status_amazon_bedrock_records_api import StatusAmazonBedrockRecordsApiOrStr


class BedrockAgentcoreControlRegistryRecordSummary(SdkBaseModel):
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

    record_version: str = Field(alias="recordVersion")
    """The version of the registry record."""

    status: StatusAmazonBedrockRecordsApiOrStr
    """The current status of the registry record. Possible values include CREATING, DRAFT, APPROVED, PENDING_APPROVAL,
    REJECTED, DEPRECATED, UPDATING, CREATE_FAILED, and UPDATE_FAILED."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the registry record was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the registry record was last updated."""


class BedrockAgentcoreControlRegistryRecordSummaryDict(TypedDict):
    registry_arn: str
    record_arn: str
    record_id: str
    name: str
    description: NotRequired[str]
    descriptor_type: DescriptorTypeAmazonBedrockRecordsApiOrStr
    record_version: str
    status: StatusAmazonBedrockRecordsApiOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
