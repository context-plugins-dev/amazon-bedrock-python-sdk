from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_capacity_providers_api import StatusAmazonBedrockCapacityProvidersApiOrStr


class UpdateCapacityProviderOutput(SdkBaseModel):
    capacity_provider_id: str = Field(alias="capacityProviderId")
    """The unique identifier of the capacity provider."""

    capacity_provider_arn: str = Field(alias="capacityProviderArn")
    """The Amazon Resource Name (ARN) of the capacity provider."""

    name: str
    """The name of the capacity provider."""

    status: StatusAmazonBedrockCapacityProvidersApiOrStr
    """The current status of the capacity provider. For possible values, see CapacityProviderStatus."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the capacity provider was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the capacity provider was last updated."""


class UpdateCapacityProviderOutputDict(TypedDict):
    capacity_provider_id: str
    capacity_provider_arn: str
    name: str
    status: StatusAmazonBedrockCapacityProvidersApiOrStr
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
