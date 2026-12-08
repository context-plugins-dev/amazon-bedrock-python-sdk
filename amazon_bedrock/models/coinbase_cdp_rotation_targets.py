from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.secret_amazon_bedrock_operations_api import SecretAmazonBedrockOperationsApiOrStr


class CoinbaseCdpRotationTargets(SdkBaseModel):
    secrets: list[SecretAmazonBedrockOperationsApiOrStr]
    """The secrets to rotate. Specify at least one value. Each secret that you specify is rotated independently. API_KEY
    - The API key that the payment connector uses to call Coinbase CDP. Rotate it as routine maintenance, or if you
    suspect that it is compromised. WALLET_SECRET - The wallet secret that signs transactions. Rotate it only if it is
    lost or compromised. Coinbase CDP allows one wallet secret per project, so it is replaced in place and signing can
    be briefly interrupted."""


class CoinbaseCdpRotationTargetsDict(TypedDict):
    secrets: list[SecretAmazonBedrockOperationsApiOrStr]
