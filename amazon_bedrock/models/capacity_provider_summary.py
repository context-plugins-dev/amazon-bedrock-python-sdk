from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_bedrock_capacity_providers_api import StatusAmazonBedrockCapacityProvidersApiOrStr


class CapacityProviderSummary(SdkBaseModel):
    capacity_provider_id: str = Field(alias="capacityProviderId")
    """The unique identifier of the capacity provider."""

    capacity_provider_arn: str = Field(alias="capacityProviderArn")
    """The Amazon Resource Name (ARN) of the capacity provider."""

    name: str
    """The name of the capacity provider."""

    status: StatusAmazonBedrockCapacityProvidersApiOrStr
    """The current status of the capacity provider. For possible values, see CapacityProviderStatus."""

    last_updated_at: str = Field(alias="lastUpdatedAt")
    """The timestamp when the capacity provider was last updated."""


class CapacityProviderSummaryDict(TypedDict):
    capacity_provider_id: str
    capacity_provider_arn: str
    name: str
    status: StatusAmazonBedrockCapacityProvidersApiOrStr
    last_updated_at: str
