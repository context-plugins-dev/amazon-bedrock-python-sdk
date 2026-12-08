from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_indexed_key import TypeIndexedKeyOrStr


class IndexedKey(SdkBaseModel):
    key: str
    """The metadata key name to index."""

    type_: TypeIndexedKeyOrStr = Field(alias="type")
    """The data type of the indexed key."""


class IndexedKeyDict(TypedDict):
    key: str
    type_: TypeIndexedKeyOrStr
