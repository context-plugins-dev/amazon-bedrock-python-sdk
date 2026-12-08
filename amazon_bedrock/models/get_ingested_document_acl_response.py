from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .document_acl import DocumentAcl, DocumentAclDict


class GetIngestedDocumentAclResponse(SdkBaseModel):
    document_acl: DocumentAcl = Field(alias="documentAcl")


class GetIngestedDocumentAclResponseDict(TypedDict):
    document_acl: DocumentAclDict
