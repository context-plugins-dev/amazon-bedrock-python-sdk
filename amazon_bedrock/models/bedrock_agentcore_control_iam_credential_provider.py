from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BedrockAgentcoreControlIamCredentialProvider(SdkBaseModel):
    service: str
    """The target Amazon Web Services service name used for SigV4 signing. This value identifies the service that the
    gateway authenticates with when making requests to the target endpoint."""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region used for SigV4 signing. If not specified, defaults to the gateway's Region."""


class BedrockAgentcoreControlIamCredentialProviderDict(TypedDict):
    service: str
    region: NotRequired[str]
