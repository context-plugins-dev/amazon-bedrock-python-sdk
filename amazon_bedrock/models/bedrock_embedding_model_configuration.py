from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .audio_configuration import AudioConfiguration, AudioConfigurationDict
from .enums.embedding_data_type import EmbeddingDataTypeOrStr
from .video_configuration import VideoConfiguration, VideoConfigurationDict


class BedrockEmbeddingModelConfiguration(SdkBaseModel):
    dimensions: Optional[int] = UNSET
    """The dimensions details for the vector configuration used on the Bedrock embeddings model."""

    embedding_data_type: Optional[EmbeddingDataTypeOrStr] = Field(default=UNSET, alias="embeddingDataType")
    """The data type for the vectors when using a model to convert text into vector embeddings. The model must support
    the specified data type for vector embeddings. Floating-point (float32) is the default data type, and is supported
    by most models for vector embeddings. See Supported embeddings models for information on the available models and
    their vector data types."""

    audio: Optional[list[AudioConfiguration]] = UNSET
    """Configuration settings for processing audio content in multimodal knowledge bases. This field is deprecated. Use
    modelConfiguration instead."""

    video: Optional[list[VideoConfiguration]] = UNSET
    """Configuration settings for processing video content in multimodal knowledge bases. This field is deprecated. Use
    modelConfiguration instead."""

    model_configuration: Optional[dict[str, Any]] = Field(default=UNSET, alias="modelConfiguration")
    """Model-specific configuration for the embedding model, provided as a JSON object. Use this field to specify
    settings that apply to the embedding model that you selected, such as how audio and video files are divided into
    segments. The fields that this object accepts depend on the embedding model. For the settings that each model
    accepts, see the documentation for that model. For an example of a CreateKnowledgeBase request that uses this field
    to configure a multimodal embedding model, see the Examples section of CreateKnowledgeBase."""


class BedrockEmbeddingModelConfigurationDict(TypedDict):
    dimensions: NotRequired[int]
    embedding_data_type: NotRequired[EmbeddingDataTypeOrStr]
    audio: NotRequired[list[AudioConfigurationDict]]
    video: NotRequired[list[VideoConfigurationDict]]
    model_configuration: NotRequired[dict[str, Any]]
