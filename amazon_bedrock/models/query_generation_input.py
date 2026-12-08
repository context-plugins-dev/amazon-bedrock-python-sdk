from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class QueryGenerationInput(SdkBaseModel):
    type_: Literal["TEXT"] = Field(default="TEXT", alias="type")
    """The type of the query."""

    text: str
    """The text of the query."""


class QueryGenerationInputDict(TypedDict):
    type_: Literal["TEXT"]
    text: str
