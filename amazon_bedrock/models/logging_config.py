from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_config import CloudWatchConfig, CloudWatchConfigDict
from .s3_config import S3Config, S3ConfigDict


class LoggingConfig(SdkBaseModel):
    cloud_watch_config: Optional[CloudWatchConfig] = Field(default=UNSET, alias="cloudWatchConfig")
    s3_config: Optional[S3Config] = Field(default=UNSET, alias="s3Config")
    text_data_delivery_enabled: Optional[bool] = Field(default=UNSET, alias="textDataDeliveryEnabled")
    """Set to include text data in the log delivery."""

    image_data_delivery_enabled: Optional[bool] = Field(default=UNSET, alias="imageDataDeliveryEnabled")
    """Set to include image data in the log delivery."""

    embedding_data_delivery_enabled: Optional[bool] = Field(default=UNSET, alias="embeddingDataDeliveryEnabled")
    """Set to include embeddings data in the log delivery."""

    video_data_delivery_enabled: Optional[bool] = Field(default=UNSET, alias="videoDataDeliveryEnabled")
    """Set to include video data in the log delivery."""

    audio_data_delivery_enabled: Optional[bool] = Field(default=UNSET, alias="audioDataDeliveryEnabled")
    """Set to include audio data in the log delivery."""


class LoggingConfigDict(TypedDict):
    cloud_watch_config: NotRequired[CloudWatchConfigDict]
    s3_config: NotRequired[S3ConfigDict]
    text_data_delivery_enabled: NotRequired[bool]
    image_data_delivery_enabled: NotRequired[bool]
    embedding_data_delivery_enabled: NotRequired[bool]
    video_data_delivery_enabled: NotRequired[bool]
    audio_data_delivery_enabled: NotRequired[bool]
