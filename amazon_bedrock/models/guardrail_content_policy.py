from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_content_filter import GuardrailContentFilter, GuardrailContentFilterDict
from .guardrail_content_filters_tier import GuardrailContentFiltersTier, GuardrailContentFiltersTierDict


class GuardrailContentPolicy(SdkBaseModel):
    filters: Optional[list[GuardrailContentFilter]] = UNSET
    """Contains the type of the content filter and how strongly it should apply to prompts and model responses."""

    tier: Optional[GuardrailContentFiltersTier] = UNSET


class GuardrailContentPolicyDict(TypedDict):
    filters: NotRequired[list[GuardrailContentFilterDict]]
    tier: NotRequired[GuardrailContentFiltersTierDict]
