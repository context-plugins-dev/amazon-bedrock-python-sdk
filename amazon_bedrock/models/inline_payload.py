from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .delete_entities_info import DeleteEntitiesInfo, DeleteEntitiesInfoDict
from .upsert_entity_info import UpsertEntityInfo, UpsertEntityInfoDict


class InlinePayload(SdkBaseModel):
    """Exactly one member is set."""

    upsert_entities_info: Optional[list[UpsertEntityInfo]] = Field(default=UNSET, alias="upsertEntitiesInfo")
    delete_entities_info: Optional[DeleteEntitiesInfo] = Field(default=UNSET, alias="deleteEntitiesInfo")


class InlinePayloadDict(TypedDict):
    upsert_entities_info: NotRequired[list[UpsertEntityInfoDict]]
    delete_entities_info: NotRequired[DeleteEntitiesInfoDict]
