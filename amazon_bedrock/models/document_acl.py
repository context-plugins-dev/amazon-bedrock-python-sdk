from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_acl_membership import DocumentAclMembership, DocumentAclMembershipDict


class DocumentAcl(SdkBaseModel):
    allow_list: Optional[DocumentAclMembership] = Field(default=UNSET, alias="allowList")
    deny_list: Optional[DocumentAclMembership] = Field(default=UNSET, alias="denyList")


class DocumentAclDict(TypedDict):
    allow_list: NotRequired[DocumentAclMembershipDict]
    deny_list: NotRequired[DocumentAclMembershipDict]
