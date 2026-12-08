from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .token_balance import TokenBalance, TokenBalanceDict


class GetPaymentInstrumentBalanceResponse(SdkBaseModel):
    payment_instrument_id: str = Field(alias="paymentInstrumentId")
    """The ID of the payment instrument."""

    token_balance: TokenBalance = Field(alias="tokenBalance")


class GetPaymentInstrumentBalanceResponseDict(TypedDict):
    payment_instrument_id: str
    token_balance: TokenBalanceDict
