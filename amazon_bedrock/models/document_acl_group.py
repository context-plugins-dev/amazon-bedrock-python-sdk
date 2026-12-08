from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_document_acl_group import TypeDocumentAclGroupOrStr


class DocumentAclGroup(SdkBaseModel):
    id: str
    """The identifier of the group."""

    type_: TypeDocumentAclGroupOrStr = Field(alias="type")
    """The membership type indicating the scope of the group entry."""


class DocumentAclGroupDict(TypedDict):
    id: str
    type_: TypeDocumentAclGroupOrStr
