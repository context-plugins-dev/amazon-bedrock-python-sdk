from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PaymentsListPaymentInstrumentsRequest(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The ARN of the payment manager that owns the payment instruments."""

    payment_connector_id: Optional[str] = Field(default=UNSET, alias="paymentConnectorId")
    """The ID of the payment connector to filter by."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Token for pagination to retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of results to return in a single response."""


class PaymentsListPaymentInstrumentsRequestDict(TypedDict):
    payment_manager_arn: str
    payment_connector_id: NotRequired[str]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
