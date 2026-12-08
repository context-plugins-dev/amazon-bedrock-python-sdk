from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RetrievalResultSqlLocation(SdkBaseModel):
    query: Optional[str] = UNSET
    """The SQL query used to retrieve the result."""


class RetrievalResultSqlLocationDict(TypedDict):
    query: NotRequired[str]
