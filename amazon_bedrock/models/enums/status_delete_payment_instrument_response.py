from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDeletePaymentInstrumentResponse(str, Enum):
    """The status of the instrument after deletion. Always DELETED for successful soft delete."""

    INITIATED = "INITIATED"
    ACTIVE = "ACTIVE"
    FAILED = "FAILED"
    DELETED = "DELETED"
    BLOCKED = "BLOCKED"

    __str__ = str.__str__


StatusDeletePaymentInstrumentResponseOrStr: TypeAlias = Annotated[
    StatusDeletePaymentInstrumentResponse | str, open_enum_validator(StatusDeletePaymentInstrumentResponse)
]
