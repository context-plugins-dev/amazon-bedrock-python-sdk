from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .available_limits import AvailableLimits, AvailableLimitsDict
from .session_limits import SessionLimits, SessionLimitsDict


class PaymentSession(SdkBaseModel):
    payment_session_id: str = Field(alias="paymentSessionId")
    """The unique identifier of the payment session."""

    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The ARN of the payment manager that owns this session."""

    limits: Optional[SessionLimits] = UNSET
    user_id: str = Field(alias="userId")
    """The user ID associated with this session."""

    expiry_time_in_minutes: int = Field(alias="expiryTimeInMinutes")
    """The session expiry time in minutes."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the session was created."""

    available_limits: Optional[AvailableLimits] = Field(default=UNSET, alias="availableLimits")
    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the session was last updated."""


class PaymentSessionDict(TypedDict):
    payment_session_id: str
    payment_manager_arn: str
    limits: NotRequired[SessionLimitsDict]
    user_id: str
    expiry_time_in_minutes: int
    created_at: RFC3339DateTime
    available_limits: NotRequired[AvailableLimitsDict]
    updated_at: RFC3339DateTime
