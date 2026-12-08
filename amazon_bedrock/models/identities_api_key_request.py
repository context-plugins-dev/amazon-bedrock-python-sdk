from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IdentitiesApiKeyRequest(SdkBaseModel):
    workload_identity_token: str = Field(alias="workloadIdentityToken")
    """The identity token of the workload from which you want to retrieve the API key."""

    resource_credential_provider_name: str = Field(alias="resourceCredentialProviderName")
    """The credential provider name for the resource from which you are retrieving the API key."""


class IdentitiesApiKeyRequestDict(TypedDict):
    workload_identity_token: str
    resource_credential_provider_name: str
