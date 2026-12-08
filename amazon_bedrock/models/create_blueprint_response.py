from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .blueprint import Blueprint, BlueprintDict


class CreateBlueprintResponse(SdkBaseModel):
    blueprint: Blueprint


class CreateBlueprintResponseDict(TypedDict):
    blueprint: BlueprintDict
