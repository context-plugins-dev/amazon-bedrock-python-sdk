from __future__ import annotations

from typing import Literal

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.chain import ChainOrStr
from .enums.network_token_balance import NetworkTokenBalanceOrStr


class TokenBalance(SdkBaseModel):
    amount: str
    """Raw balance in the smallest denomination (e.g., USDC base units where 1 USDC = 1000000)."""

    decimals: int
    """Number of decimal places for the token (e.g., 6 for USDC)."""

    token: Literal["USDC"] = "USDC"
    """The supported token for this balance."""

    network: NetworkTokenBalanceOrStr
    """The blockchain network family (ETHEREUM or SOLANA)."""

    chain: ChainOrStr
    """The specific blockchain chain."""


class TokenBalanceDict(TypedDict):
    amount: str
    decimals: int
    token: Literal["USDC"]
    network: NetworkTokenBalanceOrStr
    chain: ChainOrStr
