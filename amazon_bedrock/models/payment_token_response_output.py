from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coinbase_cdp_token_response_output import CoinbaseCdpTokenResponseOutput, CoinbaseCdpTokenResponseOutputDict
from .stripe_privy_token_response_output import StripePrivyTokenResponseOutput, StripePrivyTokenResponseOutputDict


class PaymentTokenResponseOutput(SdkBaseModel):
    """Exactly one member is set."""

    coinbase_cdp_token_response: Optional[CoinbaseCdpTokenResponseOutput] = Field(
        default=UNSET, alias="coinbaseCdpTokenResponse"
    )
    stripe_privy_token_response: Optional[StripePrivyTokenResponseOutput] = Field(
        default=UNSET, alias="stripePrivyTokenResponse"
    )


class PaymentTokenResponseOutputDict(TypedDict):
    coinbase_cdp_token_response: NotRequired[CoinbaseCdpTokenResponseOutputDict]
    stripe_privy_token_response: NotRequired[StripePrivyTokenResponseOutputDict]
