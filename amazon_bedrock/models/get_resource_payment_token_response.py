from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .payment_token_response_output import PaymentTokenResponseOutput, PaymentTokenResponseOutputDict


class GetResourcePaymentTokenResponse(SdkBaseModel):
    payment_token_response: PaymentTokenResponseOutput = Field(alias="paymentTokenResponse")
    """Exactly one member is set."""


class GetResourcePaymentTokenResponseDict(TypedDict):
    payment_token_response: PaymentTokenResponseOutputDict
