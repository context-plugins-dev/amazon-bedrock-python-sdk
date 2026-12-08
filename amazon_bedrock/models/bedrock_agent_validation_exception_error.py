from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .validation_exception_field import ValidationExceptionField, ValidationExceptionFieldDict


class BedrockAgentValidationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    field_list: Optional[list[ValidationExceptionField]] = Field(default=UNSET, alias="fieldList")
    """A list of objects containing fields that caused validation errors and their corresponding validation error
    messages."""


class BedrockAgentValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    field_list: NotRequired[list[ValidationExceptionFieldDict]]
