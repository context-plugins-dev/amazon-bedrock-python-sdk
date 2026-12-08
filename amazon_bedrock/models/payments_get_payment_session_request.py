from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PaymentsGetPaymentSessionRequest(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The ARN of the payment manager that owns this session."""

    payment_session_id: str = Field(alias="paymentSessionId")
    """The ID of the payment session to retrieve."""


class PaymentsGetPaymentSessionRequestDict(TypedDict):
    payment_manager_arn: str
    payment_session_id: str
