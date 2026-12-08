from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .blueprint import Blueprint, BlueprintDict


class GetBlueprintResponse(SdkBaseModel):
    blueprint: Blueprint


class GetBlueprintResponseDict(TypedDict):
    blueprint: BlueprintDict
