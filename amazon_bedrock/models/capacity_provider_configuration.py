from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CapacityProviderConfiguration(SdkBaseModel):
    capacity_provider_arn: str = Field(alias="capacityProviderArn")
    """The Amazon Resource Name (ARN) of the capacity provider to use for the AgentCore Runtime."""


class CapacityProviderConfigurationDict(TypedDict):
    capacity_provider_arn: str
