from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .embedding_model_configuration import EmbeddingModelConfiguration, EmbeddingModelConfigurationDict
from .enums.embedding_model_type import EmbeddingModelTypeOrStr
from .server_side_encryption_configuration import (
    ServerSideEncryptionConfiguration,
    ServerSideEncryptionConfigurationDict,
)
from .supplemental_data_storage_configuration import (
    SupplementalDataStorageConfiguration,
    SupplementalDataStorageConfigurationDict,
)


class ManagedKnowledgeBaseConfiguration(SdkBaseModel):
    embedding_model_type: Optional[EmbeddingModelTypeOrStr] = Field(default=UNSET, alias="embeddingModelType")
    """Choose CUSTOM to provide your own Bedrock embedding model ARN. Choose MANAGED to use a service-managed embedding
    model."""

    embedding_model_arn: Optional[str] = Field(default=UNSET, alias="embeddingModelArn")
    """The ARN for the embeddings model."""

    embedding_model_configuration: Optional[EmbeddingModelConfiguration] = Field(
        default=UNSET, alias="embeddingModelConfiguration"
    )
    server_side_encryption_configuration: Optional[ServerSideEncryptionConfiguration] = Field(
        default=UNSET, alias="serverSideEncryptionConfiguration"
    )
    supplemental_data_storage_configuration: Optional[SupplementalDataStorageConfiguration] = Field(
        default=UNSET, alias="supplementalDataStorageConfiguration"
    )


class ManagedKnowledgeBaseConfigurationDict(TypedDict):
    embedding_model_type: NotRequired[EmbeddingModelTypeOrStr]
    embedding_model_arn: NotRequired[str]
    embedding_model_configuration: NotRequired[EmbeddingModelConfigurationDict]
    server_side_encryption_configuration: NotRequired[ServerSideEncryptionConfigurationDict]
    supplemental_data_storage_configuration: NotRequired[SupplementalDataStorageConfigurationDict]
