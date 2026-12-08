from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PaymentsGetPaymentInstrumentRequest(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The ARN of the payment manager that owns this payment instrument."""

    payment_connector_id: Optional[str] = Field(default=UNSET, alias="paymentConnectorId")
    """The ID of the payment connector."""

    payment_instrument_id: str = Field(alias="paymentInstrumentId")
    """The ID of the payment instrument to retrieve."""


class PaymentsGetPaymentInstrumentRequestDict(TypedDict):
    payment_manager_arn: str
    payment_connector_id: NotRequired[str]
    payment_instrument_id: str
