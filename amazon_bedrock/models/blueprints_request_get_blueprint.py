from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.blueprint_stage_blueprints_request import BlueprintStageBlueprintsRequestOrStr


class BlueprintsRequestGetBlueprint(SdkBaseModel):
    blueprint_version: Optional[str] = Field(default=UNSET, alias="blueprintVersion")
    """Optional field to get a specific Blueprint version"""

    blueprint_stage: Optional[BlueprintStageBlueprintsRequestOrStr] = Field(default=UNSET, alias="blueprintStage")
    """Optional field to get a specific Blueprint stage"""


class BlueprintsRequestGetBlueprintDict(TypedDict):
    blueprint_version: NotRequired[str]
    blueprint_stage: NotRequired[BlueprintStageBlueprintsRequestOrStr]
