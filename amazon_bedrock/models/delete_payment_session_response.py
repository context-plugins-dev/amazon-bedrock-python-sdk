from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_payment_session_response import StatusDeletePaymentSessionResponseOrStr


class DeletePaymentSessionResponse(SdkBaseModel):
    status: StatusDeletePaymentSessionResponseOrStr
    """The status of the deletion. Always DELETED for successful hard delete."""


class DeletePaymentSessionResponseDict(TypedDict):
    status: StatusDeletePaymentSessionResponseOrStr
