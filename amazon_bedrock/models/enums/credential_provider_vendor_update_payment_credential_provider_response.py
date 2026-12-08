from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialProviderVendorUpdatePaymentCredentialProviderResponse(str, Enum):
    """The vendor type for the updated payment credential provider."""

    COINBASE_CDP = "CoinbaseCDP"
    STRIPE_PRIVY = "StripePrivy"

    __str__ = str.__str__


CredentialProviderVendorUpdatePaymentCredentialProviderResponseOrStr: TypeAlias = Annotated[
    CredentialProviderVendorUpdatePaymentCredentialProviderResponse | str,
    open_enum_validator(CredentialProviderVendorUpdatePaymentCredentialProviderResponse),
]
