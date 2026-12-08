from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_bedrock_runtime_guardrail_topic import ActionBedrockRuntimeGuardrailTopicOrStr


class BedrockRuntimeGuardrailTopic(SdkBaseModel):
    name: str
    """The name for the guardrail."""

    type_: Literal["DENY"] = Field(default="DENY", alias="type")
    """The type behavior that the guardrail should perform when the model detects the topic."""

    action: ActionBedrockRuntimeGuardrailTopicOrStr
    """The action the guardrail should take when it intervenes on a topic."""

    detected: Optional[bool] = UNSET
    """Indicates whether topic content that breaches the guardrail configuration is detected."""


class BedrockRuntimeGuardrailTopicDict(TypedDict):
    name: str
    type_: Literal["DENY"]
    action: ActionBedrockRuntimeGuardrailTopicOrStr
    detected: NotRequired[bool]
