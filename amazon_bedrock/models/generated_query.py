from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_generated_query import TypeGeneratedQueryOrStr


class GeneratedQuery(SdkBaseModel):
    type_: Optional[TypeGeneratedQueryOrStr] = Field(default=UNSET, alias="type")
    """The type of transformed query."""

    sql: Optional[str] = UNSET
    """An SQL query that corresponds to the natural language query."""


class GeneratedQueryDict(TypedDict):
    type_: NotRequired[TypeGeneratedQueryOrStr]
    sql: NotRequired[str]
