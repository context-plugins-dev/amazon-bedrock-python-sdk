from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StringListValidation(SdkBaseModel):
    allowed_values: Optional[list[str]] = Field(default=UNSET, alias="allowedValues")
    """Allowed values for items in this STRINGLIST field."""

    max_items: Optional[int] = Field(default=UNSET, alias="maxItems")
    """Maximum number of items in the string list."""


class StringListValidationDict(TypedDict):
    allowed_values: NotRequired[list[str]]
    max_items: NotRequired[int]
