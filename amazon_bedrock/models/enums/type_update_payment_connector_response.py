from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeUpdatePaymentConnectorResponse(str, Enum):
    """The type of the updated payment connector."""

    COINBASE_CDP = "CoinbaseCDP"
    STRIPE_PRIVY = "StripePrivy"

    __str__ = str.__str__


TypeUpdatePaymentConnectorResponseOrStr: TypeAlias = Annotated[
    TypeUpdatePaymentConnectorResponse | str, open_enum_validator(TypeUpdatePaymentConnectorResponse)
]
