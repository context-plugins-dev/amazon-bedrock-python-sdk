from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_credential_provider_item import PaymentCredentialProviderItem, PaymentCredentialProviderItemDict


class ListPaymentCredentialProvidersResponse(SdkBaseModel):
    credential_providers: list[PaymentCredentialProviderItem] = Field(alias="credentialProviders")
    """The list of payment credential providers."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Pagination token for the next page of results."""


class ListPaymentCredentialProvidersResponseDict(TypedDict):
    credential_providers: list[PaymentCredentialProviderItemDict]
    next_token: NotRequired[str]
