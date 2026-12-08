from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ChainPaymentsGetPaymentInstrumentBalanceRequest(str, Enum):
    """The specific blockchain chain to query balance on. Required because balances are chain-specific."""

    BASE = "BASE"
    BASE_SEPOLIA = "BASE_SEPOLIA"
    ETHEREUM = "ETHEREUM"
    SOLANA = "SOLANA"
    SOLANA_DEVNET = "SOLANA_DEVNET"

    __str__ = str.__str__


ChainPaymentsGetPaymentInstrumentBalanceRequestOrStr: TypeAlias = Annotated[
    ChainPaymentsGetPaymentInstrumentBalanceRequest | str,
    open_enum_validator(ChainPaymentsGetPaymentInstrumentBalanceRequest),
]
