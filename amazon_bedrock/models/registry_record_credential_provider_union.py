from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .registry_record_iam_credential_provider import (
    RegistryRecordIamCredentialProvider,
    RegistryRecordIamCredentialProviderDict,
)
from .registry_record_o_auth_credential_provider import (
    RegistryRecordOAuthCredentialProvider,
    RegistryRecordOAuthCredentialProviderDict,
)


class RegistryRecordCredentialProviderUnion(SdkBaseModel):
    """Exactly one member is set."""

    oauth_credential_provider: Optional[RegistryRecordOAuthCredentialProvider] = Field(
        default=UNSET, alias="oauthCredentialProvider"
    )
    iam_credential_provider: Optional[RegistryRecordIamCredentialProvider] = Field(
        default=UNSET, alias="iamCredentialProvider"
    )


class RegistryRecordCredentialProviderUnionDict(TypedDict):
    oauth_credential_provider: NotRequired[RegistryRecordOAuthCredentialProviderDict]
    iam_credential_provider: NotRequired[RegistryRecordIamCredentialProviderDict]
