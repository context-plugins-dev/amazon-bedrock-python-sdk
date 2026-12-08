from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .blueprint import Blueprint, BlueprintDict


class CreateBlueprintVersionResponse(SdkBaseModel):
    blueprint: Blueprint


class CreateBlueprintVersionResponseDict(TypedDict):
    blueprint: BlueprintDict
