from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_delete_payment_manager_response import StatusDeletePaymentManagerResponseOrStr


class DeletePaymentManagerResponse(SdkBaseModel):
    status: StatusDeletePaymentManagerResponseOrStr
    """The current status of the payment manager, set to DELETING when deletion is initiated. Possible values include
    CREATING, READY, UPDATING, DELETING, CREATE_FAILED, UPDATE_FAILED, and DELETE_FAILED."""

    payment_manager_id: Optional[str] = Field(default=UNSET, alias="paymentManagerId")
    """The unique identifier of the deleted payment manager."""


class DeletePaymentManagerResponseDict(TypedDict):
    status: StatusDeletePaymentManagerResponseOrStr
    payment_manager_id: NotRequired[str]
