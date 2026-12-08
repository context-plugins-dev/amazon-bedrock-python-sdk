from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GuardrailAutomatedReasoningPolicyConfig(SdkBaseModel):
    policies: list[str]
    """The list of Automated Reasoning policy ARNs to include in the guardrail configuration."""

    confidence_threshold: Optional[float] = Field(default=UNSET, alias="confidenceThreshold")
    """The confidence threshold for triggering guardrail actions based on Automated Reasoning policy violations."""


class GuardrailAutomatedReasoningPolicyConfigDict(TypedDict):
    policies: list[str]
    confidence_threshold: NotRequired[float]
