from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .guardrail_topic import GuardrailTopic, GuardrailTopicDict
from .guardrail_topics_tier import GuardrailTopicsTier, GuardrailTopicsTierDict


class GuardrailTopicPolicy(SdkBaseModel):
    topics: list[GuardrailTopic]
    """A list of policies related to topics that the guardrail should deny."""

    tier: Optional[GuardrailTopicsTier] = UNSET


class GuardrailTopicPolicyDict(TypedDict):
    topics: list[GuardrailTopicDict]
    tier: NotRequired[GuardrailTopicsTierDict]
