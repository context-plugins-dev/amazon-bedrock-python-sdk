from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class BedrockAgentcoreControlValidationException(SdkBaseModel):
    message: str
    reason: ReasonOrStr
    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")


class BedrockAgentcoreControlValidationExceptionDict(TypedDict):
    message: str
    reason: ReasonOrStr
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
