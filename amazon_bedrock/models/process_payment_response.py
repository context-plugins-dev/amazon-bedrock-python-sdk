from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.payment_type import PaymentTypeOrStr
from .payment_output import PaymentOutput, PaymentOutputDict


class ProcessPaymentResponse(SdkBaseModel):
    process_payment_id: str = Field(alias="processPaymentId")
    """The unique identifier of the processed payment."""

    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The ARN of the payment manager."""

    payment_session_id: str = Field(alias="paymentSessionId")
    """The ID of the payment session used."""

    payment_instrument_id: str = Field(alias="paymentInstrumentId")
    """The ID of the payment instrument used."""

    payment_type: PaymentTypeOrStr = Field(alias="paymentType")
    """The type of payment processed."""

    status: Literal["PROOF_GENERATED"] = "PROOF_GENERATED"
    """The status of the payment."""

    payment_output: PaymentOutput = Field(alias="paymentOutput")
    """Exactly one member is set."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the payment was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the payment was last updated."""


class ProcessPaymentResponseDict(TypedDict):
    process_payment_id: str
    payment_manager_arn: str
    payment_session_id: str
    payment_instrument_id: str
    payment_type: PaymentTypeOrStr
    status: Literal["PROOF_GENERATED"]
    payment_output: PaymentOutputDict
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
