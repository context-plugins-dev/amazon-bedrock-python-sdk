from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_bedrock_configuration_bundles_api import StatusAmazonBedrockConfigurationBundlesApiOrStr


class DeleteConfigurationBundleResponse(SdkBaseModel):
    bundle_arn: str = Field(alias="bundleArn")
    """The Amazon Resource Name (ARN) of the deleted configuration bundle."""

    bundle_id: str = Field(alias="bundleId")
    """The unique identifier of the deleted configuration bundle."""

    status: StatusAmazonBedrockConfigurationBundlesApiOrStr
    """The status of the configuration bundle deletion operation."""


class DeleteConfigurationBundleResponseDict(TypedDict):
    bundle_arn: str
    bundle_id: str
    status: StatusAmazonBedrockConfigurationBundlesApiOrStr
