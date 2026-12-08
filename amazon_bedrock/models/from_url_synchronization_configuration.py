from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .registry_record_credential_provider_configuration import (
    RegistryRecordCredentialProviderConfiguration,
    RegistryRecordCredentialProviderConfigurationDict,
)


class FromUrlSynchronizationConfiguration(SdkBaseModel):
    url: str
    """The HTTPS URL of the MCP server to synchronize from."""

    credential_provider_configurations: Optional[list[RegistryRecordCredentialProviderConfiguration]] = Field(
        default=UNSET, alias="credentialProviderConfigurations"
    )
    """Optional list of credential provider configurations for authenticating with the MCP server. At most one
    credential provider configuration can be specified."""


class FromUrlSynchronizationConfigurationDict(TypedDict):
    url: str
    credential_provider_configurations: NotRequired[list[RegistryRecordCredentialProviderConfigurationDict]]
