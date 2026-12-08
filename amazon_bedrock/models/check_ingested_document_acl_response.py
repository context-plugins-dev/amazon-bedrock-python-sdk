from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CheckIngestedDocumentAclResponse(SdkBaseModel):
    has_access: bool = Field(alias="hasAccess")
    """Specifies whether the user has access to the document based on the ingested access control list (ACL). Returns
    true if the user is allowed access, and false otherwise."""


class CheckIngestedDocumentAclResponseDict(TypedDict):
    has_access: bool
