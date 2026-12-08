from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credentials_provider_configuration import CredentialsProviderConfiguration, CredentialsProviderConfigurationDict
from .enums.provision_mode_payments_managers_connectors_request import (
    ProvisionModePaymentsManagersConnectorsRequestOrStr,
)
from .enums.type_payments_managers_connectors_request import TypePaymentsManagersConnectorsRequestOrStr


class PaymentsManagersConnectorsRequest(SdkBaseModel):
    name: str
    """The name of the payment connector."""

    description: Optional[str] = UNSET
    """A description of the payment connector."""

    type_: TypePaymentsManagersConnectorsRequestOrStr = Field(alias="type")
    """The type of payment connector, which determines the payment provider integration."""

    credential_provider_configurations: list[CredentialsProviderConfiguration] = Field(
        alias="credentialProviderConfigurations"
    )
    """The credential provider configurations for the payment connector. These configurations specify how the connector
    authenticates with the payment provider."""

    provision_mode: Optional[ProvisionModePaymentsManagersConnectorsRequestOrStr] = Field(
        default=UNSET, alias="provisionMode"
    )
    """The provision mode for creating the payment connector. If you don't specify a value, the default is MANUAL.
    MANUAL - You provide the credential provider configurations directly. QUICK_CREATE - The service orchestrates OAuth
    consent and provisions the credential provider for you."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure that the API request completes no more than one time. If you don't
    specify this field, a value is randomly generated for you. If this token matches a previous request, the service
    ignores the request, but doesn't return an error. For more information, see Ensuring idempotency."""


class PaymentsManagersConnectorsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    type_: TypePaymentsManagersConnectorsRequestOrStr
    credential_provider_configurations: list[CredentialsProviderConfigurationDict]
    provision_mode: NotRequired[ProvisionModePaymentsManagersConnectorsRequestOrStr]
    client_token: NotRequired[str]
