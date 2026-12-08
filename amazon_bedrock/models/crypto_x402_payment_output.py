from __future__ import annotations

from typing import Any

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CryptoX402PaymentOutput(SdkBaseModel):
    version: str
    """The version of the X402 protocol."""

    payload: dict[str, Any]
    """The X402 payment response payload."""


class CryptoX402PaymentOutputDict(TypedDict):
    version: str
    payload: dict[str, Any]
