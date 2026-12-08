from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.network import NetworkOrStr
from .linked_account import LinkedAccount, LinkedAccountDict


class EmbeddedCryptoWallet(SdkBaseModel):
    network: NetworkOrStr
    """The blockchain network for this embedded crypto wallet. Supported networks: ETHEREUM, SOLANA."""

    linked_accounts: list[LinkedAccount] = Field(alias="linkedAccounts")
    """List of linked accounts linked to this wallet. Each represents a way the end user can authenticate to this
    wallet."""

    wallet_address: Optional[str] = Field(default=UNSET, alias="walletAddress")
    """The wallet address on the specified blockchain network."""

    redirect_url: Optional[str] = Field(default=UNSET, alias="redirectUrl")
    """URL for the end user to complete a provider-specific action such as wallet linking or onboarding."""


class EmbeddedCryptoWalletDict(TypedDict):
    network: NetworkOrStr
    linked_accounts: list[LinkedAccountDict]
    wallet_address: NotRequired[str]
    redirect_url: NotRequired[str]
