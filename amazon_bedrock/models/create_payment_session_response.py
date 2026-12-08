from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .payment_session import PaymentSession, PaymentSessionDict


class CreatePaymentSessionResponse(SdkBaseModel):
    payment_session: PaymentSession = Field(alias="paymentSession")


class CreatePaymentSessionResponseDict(TypedDict):
    payment_session: PaymentSessionDict
