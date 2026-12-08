from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.credential_location import CredentialLocationOrStr


class GatewayApiKeyCredentialProvider(SdkBaseModel):
    provider_arn: str = Field(alias="providerArn")
    """The Amazon Resource Name (ARN) of the API key credential provider. This ARN identifies the provider in Amazon Web
    Services."""

    credential_parameter_name: Optional[str] = Field(default=UNSET, alias="credentialParameterName")
    """The name of the credential parameter for the API key. This parameter name is used when sending the API key to the
    target endpoint."""

    credential_prefix: Optional[str] = Field(default=UNSET, alias="credentialPrefix")
    """The prefix for the API key credential. This prefix is added to the API key when sending it to the target
    endpoint."""

    credential_location: Optional[CredentialLocationOrStr] = Field(default=UNSET, alias="credentialLocation")
    """The location of the API key credential. This field specifies where in the request the API key should be
    placed."""


class GatewayApiKeyCredentialProviderDict(TypedDict):
    provider_arn: str
    credential_parameter_name: NotRequired[str]
    credential_prefix: NotRequired[str]
    credential_location: NotRequired[CredentialLocationOrStr]
