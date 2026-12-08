from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PaymentsDeletePaymentSessionRequest(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The payment manager ARN. Must match the session's paymentManagerArn."""

    payment_session_id: str = Field(alias="paymentSessionId")
    """The payment session ID to delete."""


class PaymentsDeletePaymentSessionRequestDict(TypedDict):
    payment_manager_arn: str
    payment_session_id: str
