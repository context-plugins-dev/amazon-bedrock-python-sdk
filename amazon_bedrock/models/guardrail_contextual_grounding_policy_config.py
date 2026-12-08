from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_contextual_grounding_filter_config import (
    GuardrailContextualGroundingFilterConfig,
    GuardrailContextualGroundingFilterConfigDict,
)
from .guardrail_contextual_grounding_tier_config import (
    GuardrailContextualGroundingTierConfig,
    GuardrailContextualGroundingTierConfigDict,
)


class GuardrailContextualGroundingPolicyConfig(SdkBaseModel):
    filters_config: list[GuardrailContextualGroundingFilterConfig] = Field(alias="filtersConfig")
    """The filter configuration details for the guardrails contextual grounding policy."""

    tier_config: Optional[GuardrailContextualGroundingTierConfig] = Field(default=UNSET, alias="tierConfig")


class GuardrailContextualGroundingPolicyConfigDict(TypedDict):
    filters_config: list[GuardrailContextualGroundingFilterConfigDict]
    tier_config: NotRequired[GuardrailContextualGroundingTierConfigDict]
