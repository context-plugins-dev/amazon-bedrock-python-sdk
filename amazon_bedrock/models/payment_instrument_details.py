from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .embedded_crypto_wallet import EmbeddedCryptoWallet, EmbeddedCryptoWalletDict


class PaymentInstrumentDetails(SdkBaseModel):
    """Exactly one member is set."""

    embedded_crypto_wallet: Optional[EmbeddedCryptoWallet] = Field(default=UNSET, alias="embeddedCryptoWallet")


class PaymentInstrumentDetailsDict(TypedDict):
    embedded_crypto_wallet: NotRequired[EmbeddedCryptoWalletDict]
