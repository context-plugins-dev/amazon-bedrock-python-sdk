from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ValidityTerm(SdkBaseModel):
    agreement_duration: Optional[str] = Field(default=UNSET, alias="agreementDuration")
    """Describes the agreement duration."""


class ValidityTermDict(TypedDict):
    agreement_duration: NotRequired[str]
