from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .session_limits import SessionLimits, SessionLimitsDict


class PaymentsCreatePaymentSessionRequest(SdkBaseModel):
    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The ARN of the payment manager that owns this session."""

    limits: Optional[SessionLimits] = UNSET
    expiry_time_in_minutes: int = Field(alias="expiryTimeInMinutes")
    """The session expiry time in minutes. Must be between 15 and 480 minutes."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request."""


class PaymentsCreatePaymentSessionRequestDict(TypedDict):
    payment_manager_arn: str
    limits: NotRequired[SessionLimitsDict]
    expiry_time_in_minutes: int
    client_token: NotRequired[str]
