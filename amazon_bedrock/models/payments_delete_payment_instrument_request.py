from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PaymentsDeletePaymentInstrumentRequest(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The payment manager ARN. Must match the instrument's paymentManagerArn."""

    payment_connector_id: str = Field(alias="paymentConnectorId")
    """The payment connector ID. Must match the instrument's paymentConnectorId."""

    payment_instrument_id: str = Field(alias="paymentInstrumentId")
    """The payment instrument ID to delete."""


class PaymentsDeletePaymentInstrumentRequestDict(TypedDict):
    payment_manager_arn: str
    payment_connector_id: str
    payment_instrument_id: str
