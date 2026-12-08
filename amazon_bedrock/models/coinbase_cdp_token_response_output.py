from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoinbaseCdpTokenResponseOutput(SdkBaseModel):
    bearer_token: str = Field(alias="bearerToken")
    """Bearer Token for Authorization header."""

    wallet_auth_token: Optional[str] = Field(default=UNSET, alias="walletAuthToken")
    """Wallet Auth Token for X-Wallet-Auth header."""


class CoinbaseCdpTokenResponseOutputDict(TypedDict):
    bearer_token: str
    wallet_auth_token: NotRequired[str]
