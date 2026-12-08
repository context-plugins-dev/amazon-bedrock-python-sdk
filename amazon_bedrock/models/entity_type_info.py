from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EntityTypeInfo(SdkBaseModel):
    entity_type: Literal["VOCABULARY"] = Field(default="VOCABULARY", alias="entityType")
    entity_metadata: Optional[str] = Field(default=UNSET, alias="entityMetadata")


class EntityTypeInfoDict(TypedDict):
    entity_type: Literal["VOCABULARY"]
    entity_metadata: NotRequired[str]
