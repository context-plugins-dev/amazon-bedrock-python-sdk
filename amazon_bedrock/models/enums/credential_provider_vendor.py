from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CredentialProviderVendor(str, Enum):
    """The vendor type for the created payment credential provider."""

    COINBASE_CDP = "CoinbaseCDP"
    STRIPE_PRIVY = "StripePrivy"

    __str__ = str.__str__


CredentialProviderVendorOrStr: TypeAlias = Annotated[
    CredentialProviderVendor | str, open_enum_validator(CredentialProviderVendor)
]
