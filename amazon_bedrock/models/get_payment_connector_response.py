from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .credentials_provider_configuration import CredentialsProviderConfiguration, CredentialsProviderConfigurationDict
from .enums.provision_mode import ProvisionModeOrStr
from .enums.status_amazon_bedrock_connectors_api import StatusAmazonBedrockConnectorsApiOrStr
from .enums.type_get_payment_connector_response import TypeGetPaymentConnectorResponseOrStr


class GetPaymentConnectorResponse(SdkBaseModel):
    payment_connector_id: str = Field(alias="paymentConnectorId")
    """The unique identifier of the payment connector."""

    name: str
    """The name of the payment connector."""

    description: Optional[str] = UNSET
    """The description of the payment connector."""

    type_: TypeGetPaymentConnectorResponseOrStr = Field(alias="type")
    """The type of the payment connector, which determines the payment provider integration."""

    provision_mode: Optional[ProvisionModeOrStr] = Field(default=UNSET, alias="provisionMode")
    """Specifies how the payment connector was provisioned. Payment connectors that were created before this field was
    available return MANUAL. MANUAL - You provided the credential provider configurations, so you own the credentials.
    Rotate them with the payment provider, then call UpdatePaymentCredentialProvider. QUICK_CREATE - AgentCore
    provisioned the credential provider for you, so the credentials are service-managed. You can rotate them with
    RotatePaymentConnectorCredentials."""

    credential_provider_configurations: list[CredentialsProviderConfiguration] = Field(
        alias="credentialProviderConfigurations"
    )
    """The credential provider configurations for the payment connector."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the payment connector was created."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the payment connector was last updated."""

    status: StatusAmazonBedrockConnectorsApiOrStr
    """The current status of the payment connector. Possible values include CREATING, READY, UPDATING, DELETING,
    CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

    authorization_url: Optional[str] = Field(default=UNSET, alias="authorizationUrl")
    """The URL that the user must open to complete OAuth consent. This field is only present when the payment connector
    status is PENDING_AUTHENTICATION."""

    credentials_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="credentialsUpdatedAt")
    """The timestamp when the payment connector's current service-managed credentials took effect. It is first set when
    the credentials are provisioned and is updated by each rotation. This field is present only for payment connectors
    with a provisionMode of QUICK_CREATE."""


class GetPaymentConnectorResponseDict(TypedDict):
    payment_connector_id: str
    name: str
    description: NotRequired[str]
    type_: TypeGetPaymentConnectorResponseOrStr
    provision_mode: NotRequired[ProvisionModeOrStr]
    credential_provider_configurations: list[CredentialsProviderConfigurationDict]
    created_at: RFC3339DateTime
    last_updated_at: RFC3339DateTime
    status: StatusAmazonBedrockConnectorsApiOrStr
    authorization_url: NotRequired[str]
    credentials_updated_at: NotRequired[RFC3339DateTime]
