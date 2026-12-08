from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stage import StageOrStr


class BlueprintOptimizationObject(SdkBaseModel):
    blueprint_arn: str = Field(alias="blueprintArn")
    """Arn of blueprint."""

    stage: Optional[StageOrStr] = UNSET
    """Stage of blueprint."""


class BlueprintOptimizationObjectDict(TypedDict):
    blueprint_arn: str
    stage: NotRequired[StageOrStr]
