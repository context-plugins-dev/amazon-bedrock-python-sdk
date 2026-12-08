from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegistryRecordIamCredentialProvider(SdkBaseModel):
    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The Amazon Resource Name (ARN) of the IAM role to assume for SigV4 signing."""

    service: Optional[str] = UNSET
    """The SigV4 signing service name (for example, execute-api or bedrock-agentcore)."""

    region: Optional[str] = UNSET
    """The Amazon Web Services region for SigV4 signing (for example, us-west-2). If not specified, the region is
    extracted from the MCP server URL hostname, with fallback to the service's own region."""


class RegistryRecordIamCredentialProviderDict(TypedDict):
    role_arn: NotRequired[str]
    service: NotRequired[str]
    region: NotRequired[str]
