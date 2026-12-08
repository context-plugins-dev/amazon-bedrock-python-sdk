from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_delete_payment_instrument_response import StatusDeletePaymentInstrumentResponseOrStr


class DeletePaymentInstrumentResponse(SdkBaseModel):
    status: StatusDeletePaymentInstrumentResponseOrStr
    """The status of the instrument after deletion. Always DELETED for successful soft delete."""


class DeletePaymentInstrumentResponseDict(TypedDict):
    status: StatusDeletePaymentInstrumentResponseOrStr
