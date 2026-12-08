from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_delete_payment_connector_response import StatusDeletePaymentConnectorResponseOrStr


class DeletePaymentConnectorResponse(SdkBaseModel):
    status: StatusDeletePaymentConnectorResponseOrStr
    """The current status of the payment connector, set to DELETING when deletion is initiated. Possible values include
    CREATING, READY, UPDATING, DELETING, CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

    payment_connector_id: Optional[str] = Field(default=UNSET, alias="paymentConnectorId")
    """The unique identifier of the deleted payment connector."""


class DeletePaymentConnectorResponseDict(TypedDict):
    status: StatusDeletePaymentConnectorResponseOrStr
    payment_connector_id: NotRequired[str]
