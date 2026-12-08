from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdatedDescription(SdkBaseModel):
    optional_value: Optional[str] = Field(default=UNSET, alias="optionalValue")
    """Represents an optional value that is used to update the human-readable description of the resource. If not
    specified, it will clear the current description of the resource."""


class UpdatedDescriptionDict(TypedDict):
    optional_value: NotRequired[str]
