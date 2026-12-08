from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_session_summary import PaymentSessionSummary, PaymentSessionSummaryDict


class ListPaymentSessionsResponse(SdkBaseModel):
    payment_sessions: list[PaymentSessionSummary] = Field(alias="paymentSessions")
    """List of payment session summaries matching the request criteria."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Token for pagination to retrieve the next set of results."""


class ListPaymentSessionsResponseDict(TypedDict):
    payment_sessions: list[PaymentSessionSummaryDict]
    next_token: NotRequired[str]
