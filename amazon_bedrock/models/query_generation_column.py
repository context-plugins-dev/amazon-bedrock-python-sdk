from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.inclusion_query_generation_column import InclusionQueryGenerationColumnOrStr


class QueryGenerationColumn(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the column for which the other fields in this object apply."""

    description: Optional[str] = UNSET
    """A description of the column that helps the query engine understand the contents of the column."""

    inclusion: Optional[InclusionQueryGenerationColumnOrStr] = UNSET
    """Specifies whether to include or exclude the column during query generation. If you specify EXCLUDE, the column
    will be ignored. If you specify INCLUDE, all other columns in the table will be ignored."""


class QueryGenerationColumnDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    inclusion: NotRequired[InclusionQueryGenerationColumnOrStr]
