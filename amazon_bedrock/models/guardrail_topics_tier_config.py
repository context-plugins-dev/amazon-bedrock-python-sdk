from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.tier_name import TierNameOrStr


class GuardrailTopicsTierConfig(SdkBaseModel):
    tier_name: TierNameOrStr = Field(alias="tierName")
    """The tier that your guardrail uses for denied topic filters. Valid values include: CLASSIC tier – Provides
    established guardrails functionality supporting English, French, and Spanish languages. STANDARD tier – Provides a
    more robust solution than the CLASSIC tier and has more comprehensive language support. This tier requires that your
    guardrail use cross-Region inference."""


class GuardrailTopicsTierConfigDict(TypedDict):
    tier_name: TierNameOrStr
