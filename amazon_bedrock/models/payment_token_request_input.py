from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coinbase_cdp_token_request_input import CoinbaseCdpTokenRequestInput, CoinbaseCdpTokenRequestInputDict
from .stripe_privy_token_request_input import StripePrivyTokenRequestInput, StripePrivyTokenRequestInputDict


class PaymentTokenRequestInput(SdkBaseModel):
    """Exactly one member is set."""

    coinbase_cdp_token_request: Optional[CoinbaseCdpTokenRequestInput] = Field(
        default=UNSET, alias="coinbaseCdpTokenRequest"
    )
    stripe_privy_token_request: Optional[StripePrivyTokenRequestInput] = Field(
        default=UNSET, alias="stripePrivyTokenRequest"
    )


class PaymentTokenRequestInputDict(TypedDict):
    coinbase_cdp_token_request: NotRequired[CoinbaseCdpTokenRequestInputDict]
    stripe_privy_token_request: NotRequired[StripePrivyTokenRequestInputDict]
