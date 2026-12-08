from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class MatchPaths(SdkBaseModel):
    any_of: list[str] = Field(alias="anyOf")
    """A list of path patterns. The condition is met if the request path matches any of the patterns."""


class MatchPathsDict(TypedDict):
    any_of: list[str]
