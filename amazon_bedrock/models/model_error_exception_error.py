from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModelErrorExceptionError(SdkBaseModel):
    message: Optional[str] = UNSET
    original_status_code: Optional[int] = Field(default=UNSET, alias="originalStatusCode")
    """The original status code."""

    resource_name: Optional[str] = Field(default=UNSET, alias="resourceName")
    """The resource name."""


class ModelErrorExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    original_status_code: NotRequired[int]
    resource_name: NotRequired[str]
