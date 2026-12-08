from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consent_portal_idp_config import ConsentPortalIdpConfig, ConsentPortalIdpConfigDict
from .consent_portal_source import ConsentPortalSource, ConsentPortalSourceDict
from .enums.status_amazon_bedrock_identities_api import StatusAmazonBedrockIdentitiesApiOrStr


class UpdateConsentPortalResponse(SdkBaseModel):
    sources: list[ConsentPortalSource]
    """The resources served by the consent portal."""

    consent_portal_arn: str = Field(alias="consentPortalArn")
    """The Amazon Resource Name (ARN) of the consent portal."""

    consent_portal_id: str = Field(alias="consentPortalId")
    """The unique identifier of the consent portal."""

    created_at: str = Field(alias="createdAt")
    """The timestamp for when the consent portal was created."""

    description: Optional[str] = UNSET
    """The description of the consent portal."""

    execution_role_arn: str = Field(alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that the consent portal assumes to access the resources defined in
    its sources."""

    idp_config: ConsentPortalIdpConfig = Field(alias="idpConfig")
    name: str
    """The name of the consent portal."""

    portal_url: Optional[str] = Field(default=UNSET, alias="portalUrl")
    """The URL used to access the consent portal."""

    status: StatusAmazonBedrockIdentitiesApiOrStr
    """The current status of the consent portal."""

    status_reason: Optional[str] = Field(default=UNSET, alias="statusReason")
    """A message that provides additional information about the current status of the consent portal."""

    updated_at: str = Field(alias="updatedAt")
    """The timestamp for when the consent portal was last updated."""


class UpdateConsentPortalResponseDict(TypedDict):
    sources: list[ConsentPortalSourceDict]
    consent_portal_arn: str
    consent_portal_id: str
    created_at: str
    description: NotRequired[str]
    execution_role_arn: str
    idp_config: ConsentPortalIdpConfigDict
    name: str
    portal_url: NotRequired[str]
    status: StatusAmazonBedrockIdentitiesApiOrStr
    status_reason: NotRequired[str]
    updated_at: str
