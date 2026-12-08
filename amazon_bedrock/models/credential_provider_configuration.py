from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .credential_provider import CredentialProvider, CredentialProviderDict
from .enums.credential_provider_type import CredentialProviderTypeOrStr


class CredentialProviderConfiguration(SdkBaseModel):
    credential_provider_type: CredentialProviderTypeOrStr = Field(alias="credentialProviderType")
    """The type of credential provider. This field specifies which authentication method the gateway uses."""

    credential_provider: Optional[CredentialProvider] = Field(default=UNSET, alias="credentialProvider")
    """Exactly one member is set."""


class CredentialProviderConfigurationDict(TypedDict):
    credential_provider_type: CredentialProviderTypeOrStr
    credential_provider: NotRequired[CredentialProviderDict]
