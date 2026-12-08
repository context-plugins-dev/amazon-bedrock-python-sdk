from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_instrument_summary import PaymentInstrumentSummary, PaymentInstrumentSummaryDict


class ListPaymentInstrumentsResponse(SdkBaseModel):
    payment_instruments: list[PaymentInstrumentSummary] = Field(alias="paymentInstruments")
    """List of payment instrument summaries matching the request criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Token for pagination to retrieve the next set of results."""


class ListPaymentInstrumentsResponseDict(TypedDict):
    payment_instruments: list[PaymentInstrumentSummaryDict]
    next_token: NotRequired[str]
