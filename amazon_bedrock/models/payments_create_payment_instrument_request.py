from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_instrument_details import PaymentInstrumentDetails, PaymentInstrumentDetailsDict


class PaymentsCreatePaymentInstrumentRequest(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The ARN of the payment manager that owns this payment instrument."""

    payment_connector_id: str = Field(alias="paymentConnectorId")
    """The ID of the payment connector to use for this instrument."""

    payment_instrument_type: Literal["EMBEDDED_CRYPTO_WALLET"] = Field(
        default="EMBEDDED_CRYPTO_WALLET", alias="paymentInstrumentType"
    )
    """The type of payment instrument being created."""

    payment_instrument_details: PaymentInstrumentDetails = Field(alias="paymentInstrumentDetails")
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class PaymentsCreatePaymentInstrumentRequestDict(TypedDict):
    payment_manager_arn: str
    payment_connector_id: str
    payment_instrument_type: Literal["EMBEDDED_CRYPTO_WALLET"]
    payment_instrument_details: PaymentInstrumentDetailsDict
    client_token: NotRequired[str]
