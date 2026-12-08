from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_manager_summary import PaymentManagerSummary, PaymentManagerSummaryDict


class ListPaymentManagersResponse(SdkBaseModel):
    payment_managers: list[PaymentManagerSummary] = Field(alias="paymentManagers")
    """The list of payment manager summaries. For details about the fields in each summary, see the
    PaymentManagerSummary data type."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListPaymentManagersResponseDict(TypedDict):
    payment_managers: list[PaymentManagerSummaryDict]
    next_token: NotRequired[str]
