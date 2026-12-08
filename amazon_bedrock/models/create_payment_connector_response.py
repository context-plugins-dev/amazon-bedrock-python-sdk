from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .credentials_provider_configuration import CredentialsProviderConfiguration, CredentialsProviderConfigurationDict
from .enums.status_amazon_bedrock_connectors_api import StatusAmazonBedrockConnectorsApiOrStr
from .enums.type_amazon_bedrock_connectors_api import TypeAmazonBedrockConnectorsApiOrStr


class CreatePaymentConnectorResponse(SdkBaseModel):
    payment_connector_id: str = Field(alias="paymentConnectorId")
    """The unique identifier of the created payment connector."""

    payment_manager_id: str = Field(alias="paymentManagerId")
    """The unique identifier of the parent payment manager."""

    name: str
    """The name of the created payment connector."""

    type_: TypeAmazonBedrockConnectorsApiOrStr = Field(alias="type")
    """The type of the created payment connector."""

    credential_provider_configurations: list[CredentialsProviderConfiguration] = Field(
        alias="credentialProviderConfigurations"
    )
    """The credential provider configurations for the created payment connector."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the payment connector was created."""

    status: StatusAmazonBedrockConnectorsApiOrStr
    """The current status of the payment connector. Possible values include CREATING, READY, UPDATING, DELETING,
    CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

    authorization_url: Optional[str] = Field(default=UNSET, alias="authorizationUrl")
    """The URL that the user must open to complete OAuth consent. This field is only present when the payment connector
    status is PENDING_AUTHENTICATION."""


class CreatePaymentConnectorResponseDict(TypedDict):
    payment_connector_id: str
    payment_manager_id: str
    name: str
    type_: TypeAmazonBedrockConnectorsApiOrStr
    credential_provider_configurations: list[CredentialsProviderConfigurationDict]
    created_at: RFC3339DateTime
    status: StatusAmazonBedrockConnectorsApiOrStr
    authorization_url: NotRequired[str]
