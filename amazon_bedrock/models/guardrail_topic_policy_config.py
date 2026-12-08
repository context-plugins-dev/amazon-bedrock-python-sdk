from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_topic_config import GuardrailTopicConfig, GuardrailTopicConfigDict
from .guardrail_topics_tier_config import GuardrailTopicsTierConfig, GuardrailTopicsTierConfigDict


class GuardrailTopicPolicyConfig(SdkBaseModel):
    topics_config: list[GuardrailTopicConfig] = Field(alias="topicsConfig")
    """A list of policies related to topics that the guardrail should deny."""

    tier_config: Optional[GuardrailTopicsTierConfig] = Field(default=UNSET, alias="tierConfig")


class GuardrailTopicPolicyConfigDict(TypedDict):
    topics_config: list[GuardrailTopicConfigDict]
    tier_config: NotRequired[GuardrailTopicsTierConfigDict]
