from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_rotate_payment_connector_credentials_response import (
    StatusRotatePaymentConnectorCredentialsResponseOrStr,
)


class RotatePaymentConnectorCredentialsResponse(SdkBaseModel):
    payment_connector_id: str = Field(alias="paymentConnectorId")
    """The unique identifier of the payment connector."""

    payment_manager_id: str = Field(alias="paymentManagerId")
    """The unique identifier of the parent payment manager."""

    last_updated_at: RFC3339DateTime = Field(alias="lastUpdatedAt")
    """The timestamp when the payment connector was last updated, which is when the rotation completed."""

    status: StatusRotatePaymentConnectorCredentialsResponseOrStr
    """The current status of the payment connector, which is READY after a successful rotation."""


class RotatePaymentConnectorCredentialsResponseDict(TypedDict):
    payment_connector_id: str
    payment_manager_id: str
    last_updated_at: RFC3339DateTime
    status: StatusRotatePaymentConnectorCredentialsResponseOrStr
