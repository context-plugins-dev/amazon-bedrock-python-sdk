from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeGetPaymentConnectorResponse(str, Enum):
    """The type of the payment connector, which determines the payment provider integration."""

    COINBASE_CDP = "CoinbaseCDP"
    STRIPE_PRIVY = "StripePrivy"

    __str__ = str.__str__


TypeGetPaymentConnectorResponseOrStr: TypeAlias = Annotated[
    TypeGetPaymentConnectorResponse | str, open_enum_validator(TypeGetPaymentConnectorResponse)
]
