from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MppPaymentInput(SdkBaseModel):
    version: str
    """The MPP protocol version, for example "1" or "2"."""

    www_authenticate_headers: list[str] = Field(alias="wwwAuthenticateHeaders")
    """The raw WWW-Authenticate: Payment header value from the 402 response, passed verbatim. Provide exactly one entry.
    The service uses this value to generate the payment credential."""

    buyer_pays_gas_fees: Optional[bool] = Field(default=UNSET, alias="buyerPaysGasFees")
    """Authorizes the service to sign a payment whose blockchain network (gas) fees are charged to your wallet, on top
    of the payment amount. The challenge indicates who sponsors the network fees. When the challenge does not sponsor
    them, the service signs the payment only if this field is true. Otherwise it returns a validation error, so you can
    decide whether to pay the fees or obtain a challenge that sponsors them. Optional. When omitted or false, you
    decline to pay network fees. This field has no effect on challenges that already sponsor the fees."""


class MppPaymentInputDict(TypedDict):
    version: str
    www_authenticate_headers: list[str]
    buyer_pays_gas_fees: NotRequired[bool]
