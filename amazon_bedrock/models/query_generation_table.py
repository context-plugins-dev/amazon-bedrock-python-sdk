from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.inclusion import InclusionOrStr
from .query_generation_column import QueryGenerationColumn, QueryGenerationColumnDict


class QueryGenerationTable(SdkBaseModel):
    name: str
    """The name of the table for which the other fields in this object apply."""

    description: Optional[str] = UNSET
    """A description of the table that helps the query engine understand the contents of the table."""

    inclusion: Optional[InclusionOrStr] = UNSET
    """Specifies whether to include or exclude the table during query generation. If you specify EXCLUDE, the table will
    be ignored. If you specify INCLUDE, all other tables will be ignored."""

    columns: Optional[list[QueryGenerationColumn]] = UNSET
    """An array of objects, each of which defines information about a column in the table."""


class QueryGenerationTableDict(TypedDict):
    name: str
    description: NotRequired[str]
    inclusion: NotRequired[InclusionOrStr]
    columns: NotRequired[list[QueryGenerationColumnDict]]
