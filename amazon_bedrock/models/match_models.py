from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .match_model_entry import MatchModelEntry, MatchModelEntryDict


class MatchModels(SdkBaseModel):
    any_of: list[MatchModelEntry] = Field(alias="anyOf")
    """A list of model entries. The condition is met if the requested model matches any of the entries."""


class MatchModelsDict(TypedDict):
    any_of: list[MatchModelEntryDict]
