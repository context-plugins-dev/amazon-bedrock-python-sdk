from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModelStreamErrorException(SdkBaseModel):
    message: Optional[str] = UNSET
    original_status_code: Optional[int] = Field(default=UNSET, alias="originalStatusCode")
    """The original status code."""

    original_message: Optional[str] = Field(default=UNSET, alias="originalMessage")
    """The original message."""


class ModelStreamErrorExceptionDict(TypedDict):
    message: NotRequired[str]
    original_status_code: NotRequired[int]
    original_message: NotRequired[str]
