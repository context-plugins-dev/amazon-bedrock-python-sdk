from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_contextual_grounding_filter import (
    GuardrailContextualGroundingFilter,
    GuardrailContextualGroundingFilterDict,
)
from .guardrail_contextual_grounding_tier import GuardrailContextualGroundingTier, GuardrailContextualGroundingTierDict


class GuardrailContextualGroundingPolicy(SdkBaseModel):
    filters: list[GuardrailContextualGroundingFilter]
    """The filter details for the guardrails contextual grounding policy."""

    tier: Optional[GuardrailContextualGroundingTier] = UNSET


class GuardrailContextualGroundingPolicyDict(TypedDict):
    filters: list[GuardrailContextualGroundingFilterDict]
    tier: NotRequired[GuardrailContextualGroundingTierDict]
