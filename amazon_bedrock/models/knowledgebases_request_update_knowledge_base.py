from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .knowledge_base_configuration import KnowledgeBaseConfiguration, KnowledgeBaseConfigurationDict
from .metadata_configuration import MetadataConfiguration, MetadataConfigurationDict
from .storage_configuration import StorageConfiguration, StorageConfigurationDict


class KnowledgebasesRequestUpdateKnowledgeBase(SdkBaseModel):
    name: str
    """Specifies a new name for the knowledge base."""

    description: Optional[str] = UNSET
    """Specifies a new description for the knowledge base."""

    role_arn: str = Field(alias="roleArn")
    """Specifies a different Amazon Resource Name (ARN) of the IAM role with permissions to invoke API operations on the
    knowledge base."""

    knowledge_base_configuration: KnowledgeBaseConfiguration = Field(alias="knowledgeBaseConfiguration")
    storage_configuration: Optional[StorageConfiguration] = Field(default=UNSET, alias="storageConfiguration")
    metadata_configurations: Optional[list[MetadataConfiguration]] = Field(
        default=UNSET, alias="metadataConfigurations"
    )
    """Specifies up to 30 custom metadata field configurations for a managed knowledge base. The list that you specify
    replaces the existing configurations. The update removes any configuration that you leave out, and its field is no
    longer searchable. An empty list removes all configurations. If you don't specify a list, the existing
    configurations don't change."""


class KnowledgebasesRequestUpdateKnowledgeBaseDict(TypedDict):
    name: str
    description: NotRequired[str]
    role_arn: str
    knowledge_base_configuration: KnowledgeBaseConfigurationDict
    storage_configuration: NotRequired[StorageConfigurationDict]
    metadata_configurations: NotRequired[list[MetadataConfigurationDict]]
