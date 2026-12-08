from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coinbase_cdp_configuration_input import CoinbaseCdpConfigurationInput, CoinbaseCdpConfigurationInputDict
from .stripe_privy_configuration_input import StripePrivyConfigurationInput, StripePrivyConfigurationInputDict


class PaymentProviderConfigurationInput(SdkBaseModel):
    """Exactly one member is set."""

    coinbase_cdp_configuration: Optional[CoinbaseCdpConfigurationInput] = Field(
        default=UNSET, alias="coinbaseCdpConfiguration"
    )
    stripe_privy_configuration: Optional[StripePrivyConfigurationInput] = Field(
        default=UNSET, alias="stripePrivyConfiguration"
    )


class PaymentProviderConfigurationInputDict(TypedDict):
    coinbase_cdp_configuration: NotRequired[CoinbaseCdpConfigurationInputDict]
    stripe_privy_configuration: NotRequired[StripePrivyConfigurationInputDict]
