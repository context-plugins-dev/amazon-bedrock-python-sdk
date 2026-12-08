from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .video_asset_processing_configuration import (
    VideoAssetProcessingConfiguration,
    VideoAssetProcessingConfigurationDict,
)


class AssetProcessingConfiguration(SdkBaseModel):
    video: Optional[VideoAssetProcessingConfiguration] = UNSET


class AssetProcessingConfigurationDict(TypedDict):
    video: NotRequired[VideoAssetProcessingConfigurationDict]
