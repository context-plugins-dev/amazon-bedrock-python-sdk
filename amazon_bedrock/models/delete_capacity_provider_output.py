from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_amazon_bedrock_capacity_providers_api import StatusAmazonBedrockCapacityProvidersApiOrStr


class DeleteCapacityProviderOutput(SdkBaseModel):
    capacity_provider_id: str = Field(alias="capacityProviderId")
    """The unique identifier of the deleted capacity provider."""

    status: StatusAmazonBedrockCapacityProvidersApiOrStr
    """The current status of the capacity provider. For possible values, see CapacityProviderStatus."""


class DeleteCapacityProviderOutputDict(TypedDict):
    capacity_provider_id: str
    status: StatusAmazonBedrockCapacityProvidersApiOrStr
