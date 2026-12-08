from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_content_filter_config import GuardrailContentFilterConfig, GuardrailContentFilterConfigDict
from .guardrail_content_filters_tier_config import (
    GuardrailContentFiltersTierConfig,
    GuardrailContentFiltersTierConfigDict,
)


class GuardrailContentPolicyConfig(SdkBaseModel):
    filters_config: list[GuardrailContentFilterConfig] = Field(alias="filtersConfig")
    """Contains the type of the content filter and how strongly it should apply to prompts and model responses."""

    tier_config: Optional[GuardrailContentFiltersTierConfig] = Field(default=UNSET, alias="tierConfig")


class GuardrailContentPolicyConfigDict(TypedDict):
    filters_config: list[GuardrailContentFilterConfigDict]
    tier_config: NotRequired[GuardrailContentFiltersTierConfigDict]
