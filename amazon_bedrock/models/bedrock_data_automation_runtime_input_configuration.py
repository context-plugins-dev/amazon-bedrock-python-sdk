from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_processing_configuration import AssetProcessingConfiguration, AssetProcessingConfigurationDict


class BedrockDataAutomationRuntimeInputConfiguration(SdkBaseModel):
    s3_uri: str = Field(alias="s3Uri")
    """S3 uri."""

    asset_processing_configuration: Optional[AssetProcessingConfiguration] = Field(
        default=UNSET, alias="assetProcessingConfiguration"
    )


class BedrockDataAutomationRuntimeInputConfigurationDict(TypedDict):
    s3_uri: str
    asset_processing_configuration: NotRequired[AssetProcessingConfigurationDict]
