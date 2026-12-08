from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesDeletePaymentCredentialProviderRequest(SdkBaseModel):
    name: str
    """The name of the payment credential provider to delete."""


class IdentitiesDeletePaymentCredentialProviderRequestDict(TypedDict):
    name: str
