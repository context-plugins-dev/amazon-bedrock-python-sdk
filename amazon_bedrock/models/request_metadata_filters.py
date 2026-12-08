from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .request_metadata_base_filters import RequestMetadataBaseFilters, RequestMetadataBaseFiltersDict


class RequestMetadataFilters(SdkBaseModel):
    """Exactly one member is set."""

    equals: Optional[dict[str, str]] = UNSET
    """Include results where the key equals the value."""

    not_equals: Optional[dict[str, str]] = Field(default=UNSET, alias="notEquals")
    """Include results where the key does not equal the value."""

    and_all: Optional[list[RequestMetadataBaseFilters]] = Field(default=UNSET, alias="andAll")
    """Include results where all of the based filters match."""

    or_all: Optional[list[RequestMetadataBaseFilters]] = Field(default=UNSET, alias="orAll")
    """Include results where any of the base filters match."""


class RequestMetadataFiltersDict(TypedDict):
    equals: NotRequired[dict[str, str]]
    not_equals: NotRequired[dict[str, str]]
    and_all: NotRequired[list[RequestMetadataBaseFiltersDict]]
    or_all: NotRequired[list[RequestMetadataBaseFiltersDict]]
