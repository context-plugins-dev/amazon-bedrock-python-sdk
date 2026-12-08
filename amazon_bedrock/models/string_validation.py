from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class StringValidation(SdkBaseModel):
    allowed_values: list[str] = Field(alias="allowedValues")
    """Allowed values for this STRING field."""


class StringValidationDict(TypedDict):
    allowed_values: list[str]
