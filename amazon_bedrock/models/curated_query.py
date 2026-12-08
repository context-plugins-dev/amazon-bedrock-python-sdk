from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CuratedQuery(SdkBaseModel):
    natural_language: str = Field(alias="naturalLanguage")
    """An example natural language query."""

    sql: str
    """The SQL equivalent of the natural language query."""


class CuratedQueryDict(TypedDict):
    natural_language: str
    sql: str
