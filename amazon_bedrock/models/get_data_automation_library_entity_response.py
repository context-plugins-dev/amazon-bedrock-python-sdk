from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .entity_details import EntityDetails, EntityDetailsDict


class GetDataAutomationLibraryEntityResponse(SdkBaseModel):
    entity: Optional[EntityDetails] = UNSET
    """Exactly one member is set."""


class GetDataAutomationLibraryEntityResponseDict(TypedDict):
    entity: NotRequired[EntityDetailsDict]
