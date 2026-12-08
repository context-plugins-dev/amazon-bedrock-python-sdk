from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteEntitiesInfo(SdkBaseModel):
    entity_ids: list[str] = Field(alias="entityIds")


class DeleteEntitiesInfoDict(TypedDict):
    entity_ids: list[str]
