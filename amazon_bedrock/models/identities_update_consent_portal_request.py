from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consent_portal_idp_config import ConsentPortalIdpConfig, ConsentPortalIdpConfigDict


class IdentitiesUpdateConsentPortalRequest(SdkBaseModel):
    consent_portal_identifier: str = Field(alias="consentPortalIdentifier")
    """The identifier of the consent portal. You can specify either the consent portal ID or its Amazon Resource Name
    (ARN)."""

    execution_role_arn: Optional[str] = Field(default=UNSET, alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that the consent portal assumes to access the resources defined in
    its sources."""

    idp_config: Optional[ConsentPortalIdpConfig] = Field(default=UNSET, alias="idpConfig")
    description: Optional[str] = UNSET
    """The description of the consent portal."""


class IdentitiesUpdateConsentPortalRequestDict(TypedDict):
    consent_portal_identifier: str
    execution_role_arn: NotRequired[str]
    idp_config: NotRequired[ConsentPortalIdpConfigDict]
    description: NotRequired[str]
