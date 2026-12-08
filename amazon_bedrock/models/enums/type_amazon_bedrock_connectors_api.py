from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonBedrockConnectorsApi(str, Enum):
    """The type of the created payment connector."""

    COINBASE_CDP = "CoinbaseCDP"
    STRIPE_PRIVY = "StripePrivy"

    __str__ = str.__str__


TypeAmazonBedrockConnectorsApiOrStr: TypeAlias = Annotated[
    TypeAmazonBedrockConnectorsApi | str, open_enum_validator(TypeAmazonBedrockConnectorsApi)
]
