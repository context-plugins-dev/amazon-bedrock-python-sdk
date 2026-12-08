from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .compute_configuration import ComputeConfiguration, ComputeConfigurationDict
from .enums.status_amazon_bedrock_capacity_providers_api import StatusAmazonBedrockCapacityProvidersApiOrStr
from .enums.status_code import StatusCodeOrStr
from .permissions_configuration import PermissionsConfiguration, PermissionsConfigurationDict


class GetCapacityProviderOutput(SdkBaseModel):
    capacity_provider_id: str = Field(alias="capacityProviderId")
    """The unique identifier of the capacity provider."""

    capacity_provider_arn: str = Field(alias="capacityProviderArn")
    """The Amazon Resource Name (ARN) of the capacity provider."""

    name: str
    """The name of the capacity provider."""

    status: StatusAmazonBedrockCapacityProvidersApiOrStr
    """The current status of the capacity provider. For possible values, see CapacityProviderStatus."""

    description: Optional[str] = UNSET
    """The description of the capacity provider, if one was provided."""

    status_code: Optional[StatusCodeOrStr] = Field(default=UNSET, alias="statusCode")
    """A reason code for a capacity provider that is not in the READY state. Use this code for programmatic error
    handling."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """A human-readable message that describes why the capacity provider is not in the READY state. Because these
    messages can change, use statusCode for programmatic error handling."""

    permissions_configuration: PermissionsConfiguration = Field(alias="permissionsConfiguration")
    compute_configuration: ComputeConfiguration = Field(alias="computeConfiguration")
    """Exactly one member is set."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the capacity provider was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the capacity provider was last updated."""


class GetCapacityProviderOutputDict(TypedDict):
    capacity_provider_id: str
    capacity_provider_arn: str
    name: str
    status: StatusAmazonBedrockCapacityProvidersApiOrStr
    description: NotRequired[str]
    status_code: NotRequired[StatusCodeOrStr]
    status_reason: NotRequired[str]
    permissions_configuration: PermissionsConfigurationDict
    compute_configuration: ComputeConfigurationDict
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
