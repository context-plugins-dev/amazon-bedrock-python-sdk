from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesDeleteConsentPortalRequest(SdkBaseModel):
    consent_portal_identifier: str = Field(alias="consentPortalIdentifier")
    """The identifier of the consent portal. You can specify either the consent portal ID or its Amazon Resource Name
    (ARN)."""


class IdentitiesDeleteConsentPortalRequestDict(TypedDict):
    consent_portal_identifier: str
