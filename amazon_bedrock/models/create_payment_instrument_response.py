from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .payment_instrument import PaymentInstrument, PaymentInstrumentDict


class CreatePaymentInstrumentResponse(SdkBaseModel):
    payment_instrument: PaymentInstrument = Field(alias="paymentInstrument")


class CreatePaymentInstrumentResponseDict(TypedDict):
    payment_instrument: PaymentInstrumentDict
