from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .curated_query import CuratedQuery, CuratedQueryDict
from .query_generation_table import QueryGenerationTable, QueryGenerationTableDict


class QueryGenerationContext(SdkBaseModel):
    tables: Optional[list[QueryGenerationTable]] = UNSET
    """An array of objects, each of which defines information about a table in the database."""

    curated_queries: Optional[list[CuratedQuery]] = Field(default=UNSET, alias="curatedQueries")
    """An array of objects, each of which defines information about example queries to help the query engine generate
    appropriate SQL queries."""


class QueryGenerationContextDict(TypedDict):
    tables: NotRequired[list[QueryGenerationTableDict]]
    curated_queries: NotRequired[list[CuratedQueryDict]]
