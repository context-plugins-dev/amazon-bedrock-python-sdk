from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_resource_content import TypeResourceContentOrStr


class ResourceContent(SdkBaseModel):
    type_: TypeResourceContentOrStr = Field(alias="type")
    """The type of resource content."""

    uri: Optional[str] = UNSET
    """The URI of the resource content."""

    mime_type: Optional[str] = Field(default=UNSET, alias="mimeType")
    """The MIME type of the resource content."""

    text: Optional[str] = UNSET
    """The text resource content."""

    blob: Optional[str] = UNSET
    """The binary resource content."""


class ResourceContentDict(TypedDict):
    type_: TypeResourceContentOrStr
    uri: NotRequired[str]
    mime_type: NotRequired[str]
    text: NotRequired[str]
    blob: NotRequired[str]
