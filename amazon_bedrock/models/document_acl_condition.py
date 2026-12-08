from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document_acl_group import DocumentAclGroup, DocumentAclGroupDict
from .document_acl_user import DocumentAclUser, DocumentAclUserDict
from .enums.condition_operator import ConditionOperatorOrStr


class DocumentAclCondition(SdkBaseModel):
    condition_operator: Optional[ConditionOperatorOrStr] = Field(default=UNSET, alias="conditionOperator")
    """The logical operator for combining users and groups within this condition. Valid values: AND – Both a user match
    and a group match are required. OR – Either a user match or a group match is sufficient."""

    users: Optional[list[DocumentAclUser]] = UNSET
    """The list of user entries in this condition."""

    groups: Optional[list[DocumentAclGroup]] = UNSET
    """The list of group entries in this condition."""


class DocumentAclConditionDict(TypedDict):
    condition_operator: NotRequired[ConditionOperatorOrStr]
    users: NotRequired[list[DocumentAclUserDict]]
    groups: NotRequired[list[DocumentAclGroupDict]]
