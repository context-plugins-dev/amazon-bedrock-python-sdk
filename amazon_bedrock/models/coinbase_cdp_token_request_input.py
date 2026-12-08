from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.request_method import RequestMethodOrStr


class CoinbaseCdpTokenRequestInput(SdkBaseModel):
    request_method: RequestMethodOrStr = Field(alias="requestMethod")
    """The HTTP method for the payment API request."""

    request_host: Optional[str] = Field(default=UNSET, alias="requestHost")
    """The host for the payment API request. Defaults to "api.cdp.coinbase.com"."""

    request_path: str = Field(alias="requestPath")
    """The path of the payment API request."""

    include_wallet_auth_token: Optional[bool] = Field(default=UNSET, alias="includeWalletAuthToken")
    """Set to true for wallet write operations (requires walletSecret configured)."""

    request_body: Optional[str] = Field(default=UNSET, alias="requestBody")
    """Request body JSON — used to generate wallet auth JWT."""


class CoinbaseCdpTokenRequestInputDict(TypedDict):
    request_method: RequestMethodOrStr
    request_host: NotRequired[str]
    request_path: str
    include_wallet_auth_token: NotRequired[bool]
    request_body: NotRequired[str]
