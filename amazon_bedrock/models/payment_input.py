from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .crypto_x402_payment_input import CryptoX402PaymentInput, CryptoX402PaymentInputDict
from .mpp_payment_input import MppPaymentInput, MppPaymentInputDict


class PaymentInput(SdkBaseModel):
    """Exactly one member is set."""

    crypto_x402: Optional[CryptoX402PaymentInput] = Field(default=UNSET, alias="cryptoX402")
    mpp: Optional[MppPaymentInput] = UNSET


class PaymentInputDict(TypedDict):
    crypto_x402: NotRequired[CryptoX402PaymentInputDict]
    mpp: NotRequired[MppPaymentInputDict]
