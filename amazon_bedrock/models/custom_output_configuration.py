from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .blueprint_item import BlueprintItem, BlueprintItemDict
from .document_custom_output_configuration import (
    DocumentCustomOutputConfiguration,
    DocumentCustomOutputConfigurationDict,
)


class CustomOutputConfiguration(SdkBaseModel):
    blueprints: Optional[list[BlueprintItem]] = UNSET
    document: Optional[DocumentCustomOutputConfiguration] = UNSET


class CustomOutputConfigurationDict(TypedDict):
    blueprints: NotRequired[list[BlueprintItemDict]]
    document: NotRequired[DocumentCustomOutputConfigurationDict]
