from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .embedding_model_configuration import EmbeddingModelConfiguration, EmbeddingModelConfigurationDict
from .supplemental_data_storage_configuration import (
    SupplementalDataStorageConfiguration,
    SupplementalDataStorageConfigurationDict,
)


class VectorKnowledgeBaseConfiguration(SdkBaseModel):
    embedding_model_arn: str = Field(alias="embeddingModelArn")
    """The Amazon Resource Name (ARN) of the model used to create vector embeddings for the knowledge base."""

    embedding_model_configuration: Optional[EmbeddingModelConfiguration] = Field(
        default=UNSET, alias="embeddingModelConfiguration"
    )
    supplemental_data_storage_configuration: Optional[SupplementalDataStorageConfiguration] = Field(
        default=UNSET, alias="supplementalDataStorageConfiguration"
    )


class VectorKnowledgeBaseConfigurationDict(TypedDict):
    embedding_model_arn: str
    embedding_model_configuration: NotRequired[EmbeddingModelConfigurationDict]
    supplemental_data_storage_configuration: NotRequired[SupplementalDataStorageConfigurationDict]
