from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PatternObjectFilter(SdkBaseModel):
    object_type: str = Field(alias="objectType")
    """The supported object type or content type of the data source."""

    inclusion_filters: Optional[list[str]] = Field(default=UNSET, alias="inclusionFilters")
    """A list of one or more inclusion regular expression patterns to include certain object types that adhere to the
    pattern. If you specify an inclusion and exclusion filter/pattern and both match a document, the exclusion filter
    takes precedence and the document isn’t crawled."""

    exclusion_filters: Optional[list[str]] = Field(default=UNSET, alias="exclusionFilters")
    """A list of one or more exclusion regular expression patterns to exclude certain object types that adhere to the
    pattern. If you specify an inclusion and exclusion filter/pattern and both match a document, the exclusion filter
    takes precedence and the document isn’t crawled."""


class PatternObjectFilterDict(TypedDict):
    object_type: str
    inclusion_filters: NotRequired[list[str]]
    exclusion_filters: NotRequired[list[str]]
