from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PaymentsListPaymentSessionsRequest(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The ARN of the payment manager that owns the sessions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """Token for pagination to retrieve the next set of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="maxResults")
    """Maximum number of results to return in a single response."""


class PaymentsListPaymentSessionsRequestDict(TypedDict):
    payment_manager_arn: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
