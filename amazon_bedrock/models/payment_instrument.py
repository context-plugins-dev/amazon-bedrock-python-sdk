from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_bedrock_payments_api import StatusAmazonBedrockPaymentsApiOrStr
from .payment_instrument_details import PaymentInstrumentDetails, PaymentInstrumentDetailsDict


class PaymentInstrument(SdkBaseModel):
    payment_instrument_id: str = Field(alias="paymentInstrumentId")
    """The unique identifier for this payment instrument."""

    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The ARN of the payment manager that owns this payment instrument."""

    payment_connector_id: str = Field(alias="paymentConnectorId")
    """The ID of the payment connector associated with this instrument."""

    user_id: str = Field(alias="userId")
    """The user ID associated with this payment instrument."""

    payment_instrument_type: Literal["EMBEDDED_CRYPTO_WALLET"] = Field(
        default="EMBEDDED_CRYPTO_WALLET", alias="paymentInstrumentType"
    )
    """The type of payment instrument (e.g., EMBEDDED_CRYPTO_WALLET)."""

    payment_instrument_details: PaymentInstrumentDetails = Field(alias="paymentInstrumentDetails")
    """Exactly one member is set."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when this payment instrument was created."""

    status: StatusAmazonBedrockPaymentsApiOrStr
    """The current status of this payment instrument."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when this payment instrument was last updated."""


class PaymentInstrumentDict(TypedDict):
    payment_instrument_id: str
    payment_manager_arn: str
    payment_connector_id: str
    user_id: str
    payment_instrument_type: Literal["EMBEDDED_CRYPTO_WALLET"]
    payment_instrument_details: PaymentInstrumentDetailsDict
    created_at: RFC3339DateTime
    status: StatusAmazonBedrockPaymentsApiOrStr
    updated_at: RFC3339DateTime
