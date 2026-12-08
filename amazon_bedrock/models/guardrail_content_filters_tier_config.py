from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.tier_name_variant_ojbwco import TierNameVariantOjbwcoOrStr


class GuardrailContentFiltersTierConfig(SdkBaseModel):
    tier_name: TierNameVariantOjbwcoOrStr = Field(alias="tierName")
    """The tier that your guardrail uses for content filters. Valid values include: CLASSIC tier – Provides established
    guardrails functionality supporting English, French, and Spanish languages. STANDARD tier – Provides a more robust
    solution than the CLASSIC tier and has more comprehensive language support. This tier requires that your guardrail
    use cross-Region inference."""


class GuardrailContentFiltersTierConfigDict(TypedDict):
    tier_name: TierNameVariantOjbwcoOrStr
