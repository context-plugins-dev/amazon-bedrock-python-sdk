from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .payment_token_request_input import PaymentTokenRequestInput, PaymentTokenRequestInputDict


class IdentitiesPaymentTokenRequest(SdkBaseModel):
    workload_identity_token: str = Field(alias="workloadIdentityToken")
    """Workload access token for authorization."""

    resource_credential_provider_name: str = Field(alias="resourceCredentialProviderName")
    """Name of the payment credential provider to use."""

    payment_token_request: PaymentTokenRequestInput = Field(alias="paymentTokenRequest")
    """Exactly one member is set."""


class IdentitiesPaymentTokenRequestDict(TypedDict):
    workload_identity_token: str
    resource_credential_provider_name: str
    payment_token_request: PaymentTokenRequestInputDict
