from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PaymentCredentialProviderConfiguration(SdkBaseModel):
    credential_provider_arn: str = Field(alias="credentialProviderArn")
    """The Amazon Resource Name (ARN) of the credential provider that stores the authentication credentials for the
    payment provider."""


class PaymentCredentialProviderConfigurationDict(TypedDict):
    credential_provider_arn: str
