from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypePaymentConnectorSummary(str, Enum):
    """The type of the payment connector, which determines the payment provider integration."""

    COINBASE_CDP = "CoinbaseCDP"
    STRIPE_PRIVY = "StripePrivy"

    __str__ = str.__str__


TypePaymentConnectorSummaryOrStr: TypeAlias = Annotated[
    TypePaymentConnectorSummary | str, open_enum_validator(TypePaymentConnectorSummary)
]
