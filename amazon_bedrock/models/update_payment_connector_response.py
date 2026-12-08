from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .credentials_provider_configuration import CredentialsProviderConfiguration, CredentialsProviderConfigurationDict
from .enums.status_update_payment_connector_response import StatusUpdatePaymentConnectorResponseOrStr
from .enums.type_update_payment_connector_response import TypeUpdatePaymentConnectorResponseOrStr


class UpdatePaymentConnectorResponse(SdkBaseModel):
    payment_connector_id: str = Field(alias="paymentConnectorId")
    """The unique identifier of the updated payment connector."""

    payment_manager_id: str = Field(alias="paymentManagerId")
    """The unique identifier of the parent payment manager."""

    name: str
    """The name of the updated payment connector."""

    type_: TypeUpdatePaymentConnectorResponseOrStr = Field(alias="type")
    """The type of the updated payment connector."""

    credential_provider_configurations: list[CredentialsProviderConfiguration] = Field(
        alias="credentialProviderConfigurations"
    )
    """The credential provider configurations for the updated payment connector."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the payment connector was last updated."""

    status: StatusUpdatePaymentConnectorResponseOrStr
    """The current status of the updated payment connector. Possible values include CREATING, READY, UPDATING, DELETING,
    CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

    authorization_url: Optional[str] = Field(default=UNSET, alias="authorizationUrl")
    """The URL that the user must open to complete OAuth consent. This field is only present when the payment connector
    status is PENDING_AUTHENTICATION."""


class UpdatePaymentConnectorResponseDict(TypedDict):
    payment_connector_id: str
    payment_manager_id: str
    name: str
    type_: TypeUpdatePaymentConnectorResponseOrStr
    credential_provider_configurations: list[CredentialsProviderConfigurationDict]
    last_updated_at: RFC3339DateTime
    status: StatusUpdatePaymentConnectorResponseOrStr
    authorization_url: NotRequired[str]
