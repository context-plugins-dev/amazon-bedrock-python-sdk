from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesGetPaymentCredentialProviderRequest(SdkBaseModel):
    name: str
    """The name of the payment credential provider to retrieve."""


class IdentitiesGetPaymentCredentialProviderRequestDict(TypedDict):
    name: str
