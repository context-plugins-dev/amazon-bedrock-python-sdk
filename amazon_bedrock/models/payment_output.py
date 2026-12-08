from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .crypto_x402_payment_output import CryptoX402PaymentOutput, CryptoX402PaymentOutputDict
from .mpp_payment_output import MppPaymentOutput, MppPaymentOutputDict


class PaymentOutput(SdkBaseModel):
    """Exactly one member is set."""

    crypto_x402: Optional[CryptoX402PaymentOutput] = Field(default=UNSET, alias="cryptoX402")
    mpp: Optional[MppPaymentOutput] = UNSET


class PaymentOutputDict(TypedDict):
    crypto_x402: NotRequired[CryptoX402PaymentOutputDict]
    mpp: NotRequired[MppPaymentOutputDict]
