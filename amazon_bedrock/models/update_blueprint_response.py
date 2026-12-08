from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .blueprint import Blueprint, BlueprintDict


class UpdateBlueprintResponse(SdkBaseModel):
    blueprint: Blueprint


class UpdateBlueprintResponseDict(TypedDict):
    blueprint: BlueprintDict
