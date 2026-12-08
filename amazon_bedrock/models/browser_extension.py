from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_location import ResourceLocation, ResourceLocationDict


class BrowserExtension(SdkBaseModel):
    location: ResourceLocation
    """Exactly one member is set."""


class BrowserExtensionDict(TypedDict):
    location: ResourceLocationDict
