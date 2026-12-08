from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.access import AccessOrStr


class DocumentAccessControlEntry(SdkBaseModel):
    name: str
    """The user identifier."""

    type_: Literal["USER"] = Field(default="USER", alias="type")
    """The type of principal."""

    access: AccessOrStr
    """Whether to allow or deny access."""


class DocumentAccessControlEntryDict(TypedDict):
    name: str
    type_: Literal["USER"]
    access: AccessOrStr
