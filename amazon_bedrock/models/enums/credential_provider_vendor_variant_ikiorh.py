from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialProviderVendorVariantIkiorh(str, Enum):
    """The vendor type for the payment credential provider."""

    COINBASE_CDP = "CoinbaseCDP"
    STRIPE_PRIVY = "StripePrivy"

    __str__ = str.__str__


CredentialProviderVendorVariantIkiorhOrStr: TypeAlias = Annotated[
    CredentialProviderVendorVariantIkiorh | str, open_enum_validator(CredentialProviderVendorVariantIkiorh)
]
