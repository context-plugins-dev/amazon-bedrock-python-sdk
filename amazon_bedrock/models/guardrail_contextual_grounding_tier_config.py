from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.tier_name_variant_qbtufm import TierNameVariantQbtufmOrStr


class GuardrailContextualGroundingTierConfig(SdkBaseModel):
    tier_name: TierNameVariantQbtufmOrStr = Field(alias="tierName")
    """The tier that your guardrail uses for contextual grounding. Valid values include: CLASSIC tier – Provides
    established contextual grounding functionality supporting English, French, and Spanish languages. STANDARD tier –
    Provides a more robust solution than the CLASSIC tier, with support for reasoning, conversational content and more
    comprehensive language support. This tier requires that your guardrail use cross-Region inference."""


class GuardrailContextualGroundingTierConfigDict(TypedDict):
    tier_name: TierNameVariantQbtufmOrStr
