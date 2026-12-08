from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_credential_provider import IamCredentialProvider, IamCredentialProviderDict


class HarnessRemoteMcpOutboundAuth(SdkBaseModel):
    """Exactly one member is set."""

    aws_iam: Optional[IamCredentialProvider] = Field(default=UNSET, alias="awsIam")
    none: Optional[str] = UNSET
    """No authentication."""


class HarnessRemoteMcpOutboundAuthDict(TypedDict):
    aws_iam: NotRequired[IamCredentialProviderDict]
    none: NotRequired[str]
