from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.latency import LatencyOrStr


class BedrockAgentRuntimePerformanceConfiguration(SdkBaseModel):
    latency: Optional[LatencyOrStr] = UNSET
    """To use a latency-optimized version of the model, set to optimized."""


class BedrockAgentRuntimePerformanceConfigurationDict(TypedDict):
    latency: NotRequired[LatencyOrStr]
