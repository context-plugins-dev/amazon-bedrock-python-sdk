from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypePaymentsManagersConnectorsRequest(str, Enum):
    """The type of payment connector, which determines the payment provider integration."""

    COINBASE_CDP = "CoinbaseCDP"
    STRIPE_PRIVY = "StripePrivy"

    __str__ = str.__str__


TypePaymentsManagersConnectorsRequestOrStr: TypeAlias = Annotated[
    TypePaymentsManagersConnectorsRequest | str, open_enum_validator(TypePaymentsManagersConnectorsRequest)
]
