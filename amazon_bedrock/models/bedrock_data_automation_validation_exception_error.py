from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_data_automation_validation_exception_field import (
    BedrockDataAutomationValidationExceptionField,
    BedrockDataAutomationValidationExceptionFieldDict,
)


class BedrockDataAutomationValidationExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    field_list: Optional[list[BedrockDataAutomationValidationExceptionField]] = Field(default=UNSET, alias="fieldList")


class BedrockDataAutomationValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    field_list: NotRequired[list[BedrockDataAutomationValidationExceptionFieldDict]]
