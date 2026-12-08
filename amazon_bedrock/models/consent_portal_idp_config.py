from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConsentPortalIdpConfig(SdkBaseModel):
    credential_provider_arn: str = Field(alias="credentialProviderArn")
    """The Amazon Resource Name (ARN) of the OAuth2 credential provider used to authenticate end users to the consent
    portal."""

    scopes: list[str]
    """The OAuth2 scopes that the consent portal requests when authenticating end users."""

    audience: Optional[str] = UNSET
    """The audience value that the consent portal includes when requesting tokens from the identity provider."""


class ConsentPortalIdpConfigDict(TypedDict):
    credential_provider_arn: str
    scopes: list[str]
    audience: NotRequired[str]
