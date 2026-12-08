from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .payment_connector_summary import PaymentConnectorSummary, PaymentConnectorSummaryDict


class ListPaymentConnectorsResponse(SdkBaseModel):
    payment_connectors: list[PaymentConnectorSummary] = Field(alias="paymentConnectors")
    """The list of payment connector summaries. For details about the fields in each summary, see the
    PaymentConnectorSummary data type."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """If the total number of results is greater than the maxResults value provided in the request, use this token when
    making another request in the nextToken field to return the next batch of results."""


class ListPaymentConnectorsResponseDict(TypedDict):
    payment_connectors: list[PaymentConnectorSummaryDict]
    next_token: NotRequired[str]
