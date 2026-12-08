from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.optional_value import OptionalValueOrStr


class UpdatedSynchronizationType(SdkBaseModel):
    optional_value: Optional[OptionalValueOrStr] = Field(default=UNSET, alias="optionalValue")
    """The updated synchronization type value."""


class UpdatedSynchronizationTypeDict(TypedDict):
    optional_value: NotRequired[OptionalValueOrStr]
