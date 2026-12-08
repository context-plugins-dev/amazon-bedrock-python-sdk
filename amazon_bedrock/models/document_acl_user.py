from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type_document_acl_user import TypeDocumentAclUserOrStr


class DocumentAclUser(SdkBaseModel):
    id: str
    """The identifier of the user."""

    type_: TypeDocumentAclUserOrStr = Field(alias="type")
    """The membership type indicating the scope of the user entry."""


class DocumentAclUserDict(TypedDict):
    id: str
    type_: TypeDocumentAclUserOrStr
