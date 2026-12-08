from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .number_validation import NumberValidation, NumberValidationDict
from .string_list_validation import StringListValidation, StringListValidationDict
from .string_validation import StringValidation, StringValidationDict


class Validation(SdkBaseModel):
    """Exactly one member is set."""

    string_validation: Optional[StringValidation] = Field(default=UNSET, alias="stringValidation")
    string_list_validation: Optional[StringListValidation] = Field(default=UNSET, alias="stringListValidation")
    number_validation: Optional[NumberValidation] = Field(default=UNSET, alias="numberValidation")


class ValidationDict(TypedDict):
    string_validation: NotRequired[StringValidationDict]
    string_list_validation: NotRequired[StringListValidationDict]
    number_validation: NotRequired[NumberValidationDict]
