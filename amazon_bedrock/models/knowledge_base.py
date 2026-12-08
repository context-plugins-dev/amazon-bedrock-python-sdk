from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_knowledge_bases_api import StatusAmazonBedrockKnowledgeBasesApiOrStr
from .knowledge_base_configuration import KnowledgeBaseConfiguration, KnowledgeBaseConfigurationDict
from .metadata_configuration import MetadataConfiguration, MetadataConfigurationDict
from .storage_configuration import StorageConfiguration, StorageConfigurationDict


class KnowledgeBase(SdkBaseModel):
    knowledge_base_id: str = Field(alias="knowledgeBaseId")
    """The unique identifier of the knowledge base."""

    name: str
    """The name of the knowledge base."""

    knowledge_base_arn: str = Field(alias="knowledgeBaseArn")
    """The Amazon Resource Name (ARN) of the knowledge base."""

    description: Optional[str] = UNSET
    """The description of the knowledge base."""

    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the knowledge
    base."""

    knowledge_base_configuration: KnowledgeBaseConfiguration = Field(alias="knowledgeBaseConfiguration")
    storage_configuration: Optional[StorageConfiguration] = Field(default=UNSET, alias="storageConfiguration")
    status: StatusAmazonBedrockKnowledgeBasesApiOrStr
    """The status of the knowledge base. The following statuses are possible: CREATING – The knowledge base is being
    created. ACTIVE – The knowledge base is ready to be queried. DELETING – The knowledge base is being deleted.
    UPDATING – The knowledge base is being updated. FAILED – The knowledge base API operation failed."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The time the knowledge base was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The time the knowledge base was last updated."""

    failure_reasons: Optional[list[str]] = Field(default=UNSET, alias="failureReasons")
    """A list of reasons that the API operation on the knowledge base failed."""

    metadata_configurations: Optional[list[MetadataConfiguration]] = Field(
        default=UNSET, alias="metadataConfigurations"
    )
    """The custom metadata field configurations of the knowledge base. Each configuration specifies whether its field is
    searchable (ENABLED or DISABLED). If the update fails, the knowledge base status becomes UPDATE_UNSUCCESSFUL, the
    field configurations revert to their previous values, and failureReasons describes the cause. You can retry the
    update from UPDATE_UNSUCCESSFUL."""


class KnowledgeBaseDict(TypedDict):
    knowledge_base_id: str
    name: str
    knowledge_base_arn: str
    description: NotRequired[str]
    role_arn: str
    knowledge_base_configuration: KnowledgeBaseConfigurationDict
    storage_configuration: NotRequired[StorageConfigurationDict]
    status: StatusAmazonBedrockKnowledgeBasesApiOrStr
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    failure_reasons: NotRequired[list[str]]
    metadata_configurations: NotRequired[list[MetadataConfigurationDict]]
