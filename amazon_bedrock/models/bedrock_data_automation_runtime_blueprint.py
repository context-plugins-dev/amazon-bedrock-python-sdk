from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.stage import StageOrStr


class BedrockDataAutomationRuntimeBlueprint(SdkBaseModel):
    blueprint_arn: str = Field(alias="blueprintArn")
    """Arn of blueprint."""

    version: Optional[str] = UNSET
    """Version of blueprint."""

    stage: Optional[StageOrStr] = UNSET
    """Stage of blueprint."""


class BedrockDataAutomationRuntimeBlueprintDict(TypedDict):
    blueprint_arn: str
    version: NotRequired[str]
    stage: NotRequired[StageOrStr]
