from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credentials_provider_configuration import CredentialsProviderConfiguration, CredentialsProviderConfigurationDict
from .enums.type_payments_managers_connectors_request_update_payment_connector import (
    TypePaymentsManagersConnectorsRequestUpdatePaymentConnectorOrStr,
)


class PaymentsManagersConnectorsRequestUpdatePaymentConnector(SdkBaseModel):
    description: Optional[str] = UNSET
    """The updated description of the payment connector."""

    type_: Optional[TypePaymentsManagersConnectorsRequestUpdatePaymentConnectorOrStr] = Field(
        default=UNSET, alias="type"
    )
    """The updated type of the payment connector."""

    credential_provider_configurations: Optional[list[CredentialsProviderConfiguration]] = Field(
        default=UNSET, alias="credentialProviderConfigurations"
    )
    """The updated credential provider configurations for the payment connector."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""


class PaymentsManagersConnectorsRequestUpdatePaymentConnectorDict(TypedDict):
    description: NotRequired[str]
    type_: NotRequired[TypePaymentsManagersConnectorsRequestUpdatePaymentConnectorOrStr]
    credential_provider_configurations: NotRequired[list[CredentialsProviderConfigurationDict]]
    client_token: NotRequired[str]
