from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.chain_payments_get_payment_instrument_balance_request import (
    ChainPaymentsGetPaymentInstrumentBalanceRequestOrStr,
)


class PaymentsGetPaymentInstrumentBalanceRequest(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The ARN of the payment manager that owns this payment instrument."""

    payment_connector_id: str = Field(alias="paymentConnectorId")
    """The ID of the payment connector associated with this instrument."""

    payment_instrument_id: str = Field(alias="paymentInstrumentId")
    """The ID of the payment instrument to query balance for."""

    chain: ChainPaymentsGetPaymentInstrumentBalanceRequestOrStr
    """The specific blockchain chain to query balance on. Required because balances are chain-specific."""

    token: Literal["USDC"] = "USDC"
    """The token to query balance for. Only tokens supported for X402 payments are returned."""


class PaymentsGetPaymentInstrumentBalanceRequestDict(TypedDict):
    payment_manager_arn: str
    payment_connector_id: str
    payment_instrument_id: str
    chain: ChainPaymentsGetPaymentInstrumentBalanceRequestOrStr
    token: Literal["USDC"]
