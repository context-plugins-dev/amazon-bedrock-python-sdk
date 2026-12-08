from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_embedding_model_configuration import (
    BedrockEmbeddingModelConfiguration,
    BedrockEmbeddingModelConfigurationDict,
)


class EmbeddingModelConfiguration(SdkBaseModel):
    bedrock_embedding_model_configuration: Optional[BedrockEmbeddingModelConfiguration] = Field(
        default=UNSET, alias="bedrockEmbeddingModelConfiguration"
    )


class EmbeddingModelConfigurationDict(TypedDict):
    bedrock_embedding_model_configuration: NotRequired[BedrockEmbeddingModelConfigurationDict]
