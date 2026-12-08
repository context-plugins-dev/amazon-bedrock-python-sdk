from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class PaymentSessionSummary(SdkBaseModel):
    payment_session_id: str = Field(alias="paymentSessionId")
    """The unique identifier of the payment session."""

    payment_manager_arn: str = Field(alias="paymentManagerArn")
    """The ARN of the payment manager that owns this session."""

    user_id: str = Field(alias="userId")
    """The user ID associated with this session."""

    expiry_time_in_minutes: int = Field(alias="expiryTimeInMinutes")
    """The session expiry time in minutes."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp when the session was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp when the session was last updated."""


class PaymentSessionSummaryDict(TypedDict):
    payment_session_id: str
    payment_manager_arn: str
    user_id: str
    expiry_time_in_minutes: int
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
