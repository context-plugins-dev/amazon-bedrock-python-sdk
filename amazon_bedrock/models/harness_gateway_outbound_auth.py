from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .o_auth_credential_provider import OAuthCredentialProvider, OAuthCredentialProviderDict


class HarnessGatewayOutboundAuth(SdkBaseModel):
    """Exactly one member is set."""

    aws_iam: Optional[str] = Field(default=UNSET, alias="awsIam")
    """SigV4-sign requests using the agent's execution role."""

    none: Optional[str] = UNSET
    """No authentication."""

    oauth: Optional[OAuthCredentialProvider] = UNSET


class HarnessGatewayOutboundAuthDict(TypedDict):
    aws_iam: NotRequired[str]
    none: NotRequired[str]
    oauth: NotRequired[OAuthCredentialProviderDict]
