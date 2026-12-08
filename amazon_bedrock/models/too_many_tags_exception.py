from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TooManyTagsException(SdkBaseModel):
    message: Optional[str] = UNSET
    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """The name of the resource with too many tags."""


class TooManyTagsExceptionDict(TypedDict):
    message: NotRequired[str]
    resource_name: NotRequired[str]
