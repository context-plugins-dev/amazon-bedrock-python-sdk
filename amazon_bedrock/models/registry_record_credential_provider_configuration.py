from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.credential_provider_type_amazon_bedrock_records_api import (
    CredentialProviderTypeAmazonBedrockRecordsApiOrStr,
)
from .registry_record_credential_provider_union import (
    RegistryRecordCredentialProviderUnion,
    RegistryRecordCredentialProviderUnionDict,
)


class RegistryRecordCredentialProviderConfiguration(SdkBaseModel):
    credential_provider_type: CredentialProviderTypeAmazonBedrockRecordsApiOrStr = Field(alias="credentialProviderType")
    """The type of credential provider. OAUTH - OAuth-based authentication. IAM - Amazon Web Services IAM-based
    authentication using SigV4 signing."""

    credential_provider: RegistryRecordCredentialProviderUnion = Field(alias="credentialProvider")
    """Exactly one member is set."""


class RegistryRecordCredentialProviderConfigurationDict(TypedDict):
    credential_provider_type: CredentialProviderTypeAmazonBedrockRecordsApiOrStr
    credential_provider: RegistryRecordCredentialProviderUnionDict
