from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.payment_type_payments_process_payment_request import PaymentTypePaymentsProcessPaymentRequestOrStr
from .payment_input import PaymentInput, PaymentInputDict


class PaymentsProcessPaymentRequest(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The ARN of the payment manager."""

    payment_session_id: str = Field(alias="paymentSessionId")
    """The ID of the payment session."""

    payment_instrument_id: str = Field(alias="paymentInstrumentId")
    """The ID of the payment instrument to use."""

    payment_type: PaymentTypePaymentsProcessPaymentRequestOrStr = Field(alias="paymentType")
    """The type of payment to process."""

    payment_input: PaymentInput = Field(alias="paymentInput")
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class PaymentsProcessPaymentRequestDict(TypedDict):
    payment_manager_arn: str
    payment_session_id: str
    payment_instrument_id: str
    payment_type: PaymentTypePaymentsProcessPaymentRequestOrStr
    payment_input: PaymentInputDict
    client_token: NotRequired[str]
