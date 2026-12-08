from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coinbase_cdp_configuration_output import CoinbaseCdpConfigurationOutput, CoinbaseCdpConfigurationOutputDict
from .stripe_privy_configuration_output import StripePrivyConfigurationOutput, StripePrivyConfigurationOutputDict


class PaymentProviderConfigurationOutput(SdkBaseModel):
    """Exactly one member is set."""

    coinbase_cdp_configuration: Optional[CoinbaseCdpConfigurationOutput] = Field(
        default=UNSET, alias="coinbaseCdpConfiguration"
    )
    stripe_privy_configuration: Optional[StripePrivyConfigurationOutput] = Field(
        default=UNSET, alias="stripePrivyConfiguration"
    )


class PaymentProviderConfigurationOutputDict(TypedDict):
    coinbase_cdp_configuration: NotRequired[CoinbaseCdpConfigurationOutputDict]
    stripe_privy_configuration: NotRequired[StripePrivyConfigurationOutputDict]
