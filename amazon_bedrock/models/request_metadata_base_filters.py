from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RequestMetadataBaseFilters(SdkBaseModel):
    equals: Optional[dict[str, str]] = UNSET
    """Include results where the key equals the value."""

    not_equals: Optional[dict[str, str]] = Field(default=UNSET, alias="notEquals")
    """Include results where the key does not equal the value."""


class RequestMetadataBaseFiltersDict(TypedDict):
    equals: NotRequired[dict[str, str]]
    not_equals: NotRequired[dict[str, str]]
