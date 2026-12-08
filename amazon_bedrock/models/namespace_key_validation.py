from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NamespaceKeyValidation(SdkBaseModel):
    allowed_values: Optional[list[str]] = Field(default=UNSET, alias="allowedValues")
    """The allowed values for this namespace variable key."""

    regex_pattern: Optional[str] = Field(default=UNSET, alias="regexPattern")
    """A regex pattern that the namespace variable key-value must match."""


class NamespaceKeyValidationDict(TypedDict):
    allowed_values: NotRequired[list[str]]
    regex_pattern: NotRequired[str]
