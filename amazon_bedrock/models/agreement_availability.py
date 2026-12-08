from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_agreement_availability import StatusAgreementAvailabilityOrStr


class AgreementAvailability(SdkBaseModel):
    status: StatusAgreementAvailabilityOrStr
    """Status of the agreement."""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Error message."""


class AgreementAvailabilityDict(TypedDict):
    status: StatusAgreementAvailabilityOrStr
    error_message: NotRequired[str]
