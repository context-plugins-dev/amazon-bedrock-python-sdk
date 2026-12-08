from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialProviderVendorVariantJwchpm(str, Enum):
    """The vendor type for the payment credential provider (e.g., CoinbaseCDP, StripePrivy)."""

    COINBASE_CDP = "CoinbaseCDP"
    STRIPE_PRIVY = "StripePrivy"

    __str__ = str.__str__


CredentialProviderVendorVariantJwchpmOrStr: TypeAlias = Annotated[
    CredentialProviderVendorVariantJwchpm | str, open_enum_validator(CredentialProviderVendorVariantJwchpm)
]
