from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .match_principal_entry import MatchPrincipalEntry, MatchPrincipalEntryDict


class MatchPrincipals(SdkBaseModel):
    any_of: list[MatchPrincipalEntry] = Field(alias="anyOf")
    """A list of principal entries. The condition is met if any of the entries match the caller's identity."""


class MatchPrincipalsDict(TypedDict):
    any_of: list[MatchPrincipalEntryDict]
