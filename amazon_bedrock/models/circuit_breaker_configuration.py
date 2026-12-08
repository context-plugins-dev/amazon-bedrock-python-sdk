from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.mode_amazon_bedrock_rules_api import ModeAmazonBedrockRulesApiOrStr


class CircuitBreakerConfiguration(SdkBaseModel):
    mode: Optional[ModeAmazonBedrockRulesApiOrStr] = UNSET
    """Specifies whether you want the circuit breaker turned on. To turn it off, set this value to DISABLED. The default
    is ENABLED."""


class CircuitBreakerConfigurationDict(TypedDict):
    mode: NotRequired[ModeAmazonBedrockRulesApiOrStr]
