from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .consent_portal_idp_config import ConsentPortalIdpConfig, ConsentPortalIdpConfigDict
from .consent_portal_source import ConsentPortalSource, ConsentPortalSourceDict


class IdentitiesCreateConsentPortalRequest(SdkBaseModel):
    execution_role_arn: str = Field(alias="executionRoleArn")
    """The Amazon Resource Name (ARN) of the IAM role that the consent portal assumes to access the resources defined in
    its sources."""

    idp_config: ConsentPortalIdpConfig = Field(alias="idpConfig")
    name: str
    """The name of the consent portal. The name must be unique within your account."""

    sources: list[ConsentPortalSource]
    """The resources served by the consent portal. Currently, we only support type agentcore-gateway."""

    description: Optional[str] = UNSET
    """The description of the consent portal."""

    tags: Optional[dict[str, str]] = UNSET
    """A map of tag keys and values to assign to the consent portal. Tags enable you to categorize your resources in
    different ways, for example, by purpose, owner, or environment."""


class IdentitiesCreateConsentPortalRequestDict(TypedDict):
    execution_role_arn: str
    idp_config: ConsentPortalIdpConfigDict
    name: str
    sources: list[ConsentPortalSourceDict]
    description: NotRequired[str]
    tags: NotRequired[dict[str, str]]
