from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_acl_condition import DocumentAclCondition, DocumentAclConditionDict
from .enums.member_relation import MemberRelationOrStr


class DocumentAclMembership(SdkBaseModel):
    member_relation: Optional[MemberRelationOrStr] = Field(default=UNSET, alias="memberRelation")
    """The logical relation between conditions. Valid values: AND – All conditions must match. OR – At least one
    condition must match."""

    conditions: Optional[list[DocumentAclCondition]] = UNSET
    """The list of conditions that determine membership."""


class DocumentAclMembershipDict(TypedDict):
    member_relation: NotRequired[MemberRelationOrStr]
    conditions: NotRequired[list[DocumentAclConditionDict]]
