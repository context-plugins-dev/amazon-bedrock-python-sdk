from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StripePrivyTokenRequestInput(SdkBaseModel):
    request_host: Optional[str] = Field(default=UNSET, alias="requestHost")
    """The host for the Privy API request. Defaults to "api.privy.io"."""

    request_path: str = Field(alias="requestPath")
    """The path of the Stripe Privy API request."""

    request_body: str = Field(alias="requestBody")
    """Request body JSON for the Privy API call."""

    include_authorization_signature: Optional[bool] = Field(default=UNSET, alias="includeAuthorizationSignature")
    """Set to true to generate privy-authorization-signature."""


class StripePrivyTokenRequestInputDict(TypedDict):
    request_host: NotRequired[str]
    request_path: str
    request_body: str
    include_authorization_signature: NotRequired[bool]
