from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bedrock_agentcore_control_iam_credential_provider import (
    BedrockAgentcoreControlIamCredentialProvider,
    BedrockAgentcoreControlIamCredentialProviderDict,
)
from .bedrock_agentcore_control_o_auth_credential_provider import (
    BedrockAgentcoreControlOAuthCredentialProvider,
    BedrockAgentcoreControlOAuthCredentialProviderDict,
)
from .gateway_api_key_credential_provider import GatewayApiKeyCredentialProvider, GatewayApiKeyCredentialProviderDict


class CredentialProvider(SdkBaseModel):
    """Exactly one member is set."""

    oauth_credential_provider: Optional[BedrockAgentcoreControlOAuthCredentialProvider] = Field(
        default=UNSET, alias="oauthCredentialProvider"
    )
    api_key_credential_provider: Optional[GatewayApiKeyCredentialProvider] = Field(
        default=UNSET, alias="apiKeyCredentialProvider"
    )
    iam_credential_provider: Optional[BedrockAgentcoreControlIamCredentialProvider] = Field(
        default=UNSET, alias="iamCredentialProvider"
    )


class CredentialProviderDict(TypedDict):
    oauth_credential_provider: NotRequired[BedrockAgentcoreControlOAuthCredentialProviderDict]
    api_key_credential_provider: NotRequired[GatewayApiKeyCredentialProviderDict]
    iam_credential_provider: NotRequired[BedrockAgentcoreControlIamCredentialProviderDict]
