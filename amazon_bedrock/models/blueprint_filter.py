from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.blueprint_stage import BlueprintStageOrStr


class BlueprintFilter(SdkBaseModel):
    blueprint_arn: str = Field(alias="blueprintArn")
    blueprint_version: Optional[str] = Field(default=UNSET, alias="blueprintVersion")
    blueprint_stage: Optional[BlueprintStageOrStr] = Field(default=UNSET, alias="blueprintStage")


class BlueprintFilterDict(TypedDict):
    blueprint_arn: str
    blueprint_version: NotRequired[str]
    blueprint_stage: NotRequired[BlueprintStageOrStr]
