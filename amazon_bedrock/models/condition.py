from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .match_models import MatchModels, MatchModelsDict
from .match_paths import MatchPaths, MatchPathsDict
from .match_principals import MatchPrincipals, MatchPrincipalsDict


class Condition(SdkBaseModel):
    """Exactly one member is set."""

    match_principals: Optional[MatchPrincipals] = Field(default=UNSET, alias="matchPrincipals")
    match_paths: Optional[MatchPaths] = Field(default=UNSET, alias="matchPaths")
    match_models: Optional[MatchModels] = Field(default=UNSET, alias="matchModels")


class ConditionDict(TypedDict):
    match_principals: NotRequired[MatchPrincipalsDict]
    match_paths: NotRequired[MatchPathsDict]
    match_models: NotRequired[MatchModelsDict]
