from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypePaymentsManagersConnectorsRequestUpdatePaymentConnector(str, Enum):
    """The updated type of the payment connector."""

    COINBASE_CDP = "CoinbaseCDP"
    STRIPE_PRIVY = "StripePrivy"

    __str__ = str.__str__


TypePaymentsManagersConnectorsRequestUpdatePaymentConnectorOrStr: TypeAlias = Annotated[
    TypePaymentsManagersConnectorsRequestUpdatePaymentConnector | str,
    open_enum_validator(TypePaymentsManagersConnectorsRequestUpdatePaymentConnector),
]
