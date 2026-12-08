from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IamCredentialProvider(SdkBaseModel):
    service: str
    """The name of the Amazon Web Services service used for SigV4 signing. This value identifies the service to
    authenticate with when sending requests to the target endpoint."""

    region: Optional[str] = UNSET
    """The Amazon Web Services Region used for SigV4 signing. If not specified, defaults to the Region of the resource
    that makes the request."""


class IamCredentialProviderDict(TypedDict):
    service: str
    region: NotRequired[str]
