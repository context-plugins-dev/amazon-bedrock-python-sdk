from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CryptoX402PaymentInput(SdkBaseModel):
    version: str
    """The version of the X402 protocol."""

    payload: dict[str, Any]
    """The X402 payment payload."""

    permit2_allowance_limit: Optional[str] = Field(default=UNSET, alias="permit2AllowanceLimit")
    """The maximum on-chain Permit2 allowance to grant before signing the payment authorization, in the asset's smallest
    denomination. This field is valid only for the upto (metered) scheme; supplying it for the exact scheme returns a
    validation error. When set, the service approves an ERC-20 allowance for this amount before processing the payment.
    The approval sets, rather than adds to, the wallet's allowance. Set this field only when the wallet needs approving,
    for example on its first upto payment, to avoid a redundant on-chain transaction. Omit the field to skip allowance
    handling. This is the de"""


class CryptoX402PaymentInputDict(TypedDict):
    version: str
    payload: dict[str, Any]
    permit2_allowance_limit: NotRequired[str]
