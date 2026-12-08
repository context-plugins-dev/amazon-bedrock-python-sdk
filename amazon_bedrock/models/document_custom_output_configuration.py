from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .blueprint_item import BlueprintItem, BlueprintItemDict


class DocumentCustomOutputConfiguration(SdkBaseModel):
    fallback_blueprints: Optional[list[BlueprintItem]] = Field(default=UNSET, alias="fallbackBlueprints")


class DocumentCustomOutputConfigurationDict(TypedDict):
    fallback_blueprints: NotRequired[list[BlueprintItemDict]]
