from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .coinbase_cdp_rotation_targets import CoinbaseCdpRotationTargets, CoinbaseCdpRotationTargetsDict


class CredentialRotationConfig(SdkBaseModel):
    """Exactly one member is set."""

    coinbase_cdp: Optional[CoinbaseCdpRotationTargets] = Field(default=UNSET, alias="coinbaseCDP")


class CredentialRotationConfigDict(TypedDict):
    coinbase_cdp: NotRequired[CoinbaseCdpRotationTargetsDict]
